// Surrogate search only. Adjoint derivatives for a midpoint Strang step.
#include <array>
#include <cmath>
#include <complex>
#include <vector>
using C = std::complex<double>;
using Vec = std::array<C,256>;

static void rotate(Vec &v, double theta) {
    double c=std::cos(theta), s=std::sin(theta);
    C b(0,-s);
    for (int bit=1;bit<256;bit*=2) {
        for(int j=0;j<256;j+=2*bit)
            for(int i=j;i<j+bit;i++){
                C l=v[i],r=v[i+bit];
                v[i]=c*l+b*r;v[i+bit]=b*l+c*r;
            }
    }
}

extern "C" double score(int n, double dt, const double* energies,
                        const double* amp,const double* det, double* da,double* dd) {
    std::vector<Vec> half(n), middle(n), end(n);
    Vec base,u{};
    u[0]=1;
    for(int i=0;i<256;i++) base[i]=std::polar(1.,-.5*dt*energies[i]);
    for(int t=0;t<n;t++){
        C p=std::polar(1.,.5*dt*det[t]), powers[9]={1.};
        for(int i=1;i<=8;i++)powers[i]=powers[i-1]*p;
        for(int i=0;i<256;i++) {
            half[t][i]=base[i]*powers[__builtin_popcount(i)];
            u[i]*=half[t][i];
        }
        rotate(u,.5*dt*amp[t]);
        middle[t]=u;
        for(int i=0;i<256;i++) u[i]*=half[t][i];
        end[t]=u;
    }
    Vec v{};
    v[85]=v[170]=(u[85]+u[170])*.5;
    double ret=2*std::norm(v[85]);
    for(int t=n-1;t>=0;t--){
        double a=0,d=0;
        for(int i=0;i<256;i++) {
            d-=__builtin_popcount(i)*std::imag(std::conj(v[i])*end[t][i]);
            v[i]*=std::conj(half[t][i]);
            C adj=0;
            for(int k=1;k<256;k*=2)adj+=middle[t][i^k];
            a+=std::imag(std::conj(v[i])*adj);
        }
        rotate(v,-.5*dt*amp[t]);
        for(int i=0;i<256;i++) {
            v[i]*=std::conj(half[t][i]);
            if(t)d-=__builtin_popcount(i)*std::imag(std::conj(v[i])*end[t-1][i]);
        }
        da[t]=dt*a; dd[t]=dt*d;
    }
    return ret;
}

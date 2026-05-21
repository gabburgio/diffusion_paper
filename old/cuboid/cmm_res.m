
% Increase counter:

if (exist('idx', 'var'));
  idx = idx + 1;
else;
  idx = 1;
end;

% Version, title and date:

VERSION                   (idx, [1:  13]) = 'Serpent 2.2.1' ;
COMPILE_DATE              (idx, [1:  20]) = 'Jul 19 2025 10:29:53' ;
DEBUG                     (idx, 1)        = 0 ;
TITLE                     (idx, [1:   8]) = 'Untitled' ;
CONFIDENTIAL_DATA         (idx, 1)        = 0 ;
INPUT_FILE_NAME           (idx, [1:  35]) = '/dss/dsshome1/0F/ge65rud2/paper/cmm' ;
WORKING_DIRECTORY         (idx, [1:  25]) = '/dss/dsshome1/0F/ge65rud2' ;
HOSTNAME                  (idx, [1:  13]) = 'htrpr03c01s01' ;
CPU_TYPE                  (idx, [1:  40]) = 'Intel(R) Xeon(R) Gold 6230 CPU @ 2.10GHz' ;
CPU_MHZ                   (idx, 1)        = 83898371.0 ;
START_DATE                (idx, [1:  24]) = 'Thu Oct 23 18:59:34 2025' ;
COMPLETE_DATE             (idx, [1:  24]) = 'Thu Oct 23 18:59:48 2025' ;

% Run parameters:

POP                       (idx, 1)        = 80000 ;
CYCLES                    (idx, 1)        = 800 ;
SKIP                      (idx, 1)        = 200 ;
BATCH_INTERVAL            (idx, 1)        = 100 ;
SRC_NORM_MODE             (idx, 1)        = 2 ;
SEED                      (idx, 1)        = 1439390399 ;
UFS_MODE                  (idx, 1)        = 0 ;
UFS_ORDER                 (idx, 1)        = 1.00000 ;
NEUTRON_TRANSPORT_MODE    (idx, 1)        = 1 ;
PHOTON_TRANSPORT_MODE     (idx, 1)        = 0 ;
GROUP_CONSTANT_GENERATION (idx, 1)        = 1 ;
B1_CALCULATION            (idx, [1:  3])  = [ 0 0 0 ] ;
B1_IMPLICIT_LEAKAGE       (idx, 1)        = 0 ;
B1_BURNUP_CORRECTION      (idx, 1)        = 0 ;

CRIT_SPEC_MODE            (idx, 1)        = 0 ;
IMPLICIT_REACTION_RATES   (idx, 1)        = 1 ;

% Optimization:

OPTIMIZATION_MODE         (idx, 1)        = 4 ;
RECONSTRUCT_MICROXS       (idx, 1)        = 1 ;
RECONSTRUCT_MACROXS       (idx, 1)        = 1 ;
DOUBLE_INDEXING           (idx, 1)        = 0 ;
MG_MAJORANT_MODE          (idx, 1)        = 0 ;

% Parallelization:

MPI_TASKS                 (idx, 1)        = 80 ;
OMP_THREADS               (idx, 1)        = 20 ;
MPI_REPRODUCIBILITY       (idx, 1)        = 0 ;
OMP_REPRODUCIBILITY       (idx, 1)        = 1 ;
OMP_HISTORY_PROFILE       (idx, [1:  20]) = [  9.56688E-01  9.99238E-01  1.00852E+00  1.00173E+00  9.95205E-01  1.00018E+00  1.01072E+00  1.01130E+00  1.00802E+00  1.00173E+00  9.79950E-01  1.00325E+00  1.00934E+00  9.93068E-01  9.97521E-01  9.98759E-01  1.00918E+00  1.01018E+00  1.00245E+00  1.00295E+00  ];
SHARE_BUF_ARRAY           (idx, 1)        = 0 ;
SHARE_RES2_ARRAY          (idx, 1)        = 1 ;
OMP_SHARED_QUEUE_LIM      (idx, 1)        = 0 ;

% File paths:

XS_DATA_FILE_PATH         (idx, [1: 113]) = '/dss/dssfs02/lwp-dss-0001/pn34pe/pn34pe-dss-0000/Cross_Sections/ENDF7.1-edepmode/sss_endfb7_edepmode_photon.xdata' ;
DECAY_DATA_FILE_PATH      (idx, [1: 104]) = '/dss/dssfs02/lwp-dss-0001/pn34pe/pn34pe-dss-0000/Cross_Sections/ENDF7.1-edepmode/sss_endfb7_edepmode.dec' ;
SFY_DATA_FILE_PATH        (idx, [1:   3]) = 'N/A' ;
NFY_DATA_FILE_PATH        (idx, [1: 104]) = '/dss/dssfs02/lwp-dss-0001/pn34pe/pn34pe-dss-0000/Cross_Sections/ENDF7.1-edepmode/sss_endfb7_edepmode.nfy' ;
BRA_DATA_FILE_PATH        (idx, [1:   3]) = 'N/A' ;

% Collision and reaction sampling (neutrons/photons):

MIN_MACROXS               (idx, [1:   4]) = [  5.00000E-02 0.0E+00  0.00000E+00 0.0E+00 ];
DT_THRESH                 (idx, [1:   2]) = [  9.00000E-01  9.00000E-01 ] ;
ST_FRAC                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
DT_FRAC                   (idx, [1:   4]) = [  1.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
DT_EFF                    (idx, [1:   4]) = [  9.94044E-01 1.9E-06  0.00000E+00 0.0E+00 ];
REA_SAMPLING_EFF          (idx, [1:   4]) = [  1.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
REA_SAMPLING_FAIL         (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
TOT_COL_EFF               (idx, [1:   4]) = [  9.94044E-01 1.9E-06  0.00000E+00 0.0E+00 ];
AVG_TRACKING_LOOPS        (idx, [1:   8]) = [  1.99105E+00 6.1E-06  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
CELL_SEARCH_FRAC          (idx, [1:  10]) = [  9.98873E-01 4.0E-05  1.12733E-03 0.03570  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
AVG_TRACKS                (idx, [1:   4]) = [  3.49309E+03 0.00212  0.00000E+00 0.0E+00 ];
AVG_REAL_COL              (idx, [1:   4]) = [  3.49309E+03 0.00212  0.00000E+00 0.0E+00 ];
AVG_VIRT_COL              (idx, [1:   4]) = [  2.09297E+01 0.00216  0.00000E+00 0.0E+00 ];
AVG_SURF_CROSS            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
LOST_PARTICLES            (idx, 1)        = 0 ;

% Run statistics:

CYCLE_IDX                 (idx, 1)        = 800 ;
SIMULATED_HISTORIES       (idx, 1)        = 801274 ;
MEAN_POP_SIZE             (idx, [1:   2]) = [  1.00157E+03 0.00022 ] ;
MEAN_POP_WGT              (idx, [1:   2]) = [  1.00157E+03 0.00022 ] ;
SIMULATION_COMPLETED      (idx, 1)        = 1 ;

% Running times:

TOT_CPU_TIME              (idx, 1)        =  3.65026E+00 ;
RUNNING_TIME              (idx, 1)        =  2.44550E-01 ;
INIT_TIME                 (idx, [1:   2]) = [  6.22333E-02  6.22333E-02 ] ;
PROCESS_TIME              (idx, [1:   2]) = [  9.66668E-04  9.66668E-04 ] ;
TRANSPORT_CYCLE_TIME      (idx, [1:   3]) = [  1.81350E-01  1.81350E-01  0.00000E+00 ] ;
MPI_OVERHEAD_TIME         (idx, [1:   2]) = [  2.49167E-02  1.63333E-03 ] ;
ESTIMATED_RUNNING_TIME    (idx, [1:   2]) = [  2.42900E-01  0.00000E+00 ] ;
CPU_USAGE                 (idx, 1)        = 14.92646 ;
TRANSPORT_CPU_USAGE       (idx, [1:   2]) = [  2.00201E+01 0.00016 ];
OMP_PARALLEL_FRAC         (idx, 1)        =  5.93880E-01 ;

% Memory usage:

AVAIL_MEM                 (idx, 1)        = 192112.43 ;
ALLOC_MEMSIZE             (idx, 1)        = 732.76 ;
MEMSIZE                   (idx, 1)        = 504.87 ;
XS_MEMSIZE                (idx, 1)        = 223.07 ;
MAT_MEMSIZE               (idx, 1)        = 12.58 ;
RES_MEMSIZE               (idx, 1)        = 1.75 ;
IFC_MEMSIZE               (idx, 1)        = 0.00 ;
MISC_MEMSIZE              (idx, 1)        = 267.48 ;
UNKNOWN_MEMSIZE           (idx, 1)        = 0.00 ;
UNUSED_MEMSIZE            (idx, 1)        = 227.89 ;

% Geometry parameters:

TOT_CELLS                 (idx, 1)        = 2 ;
UNION_CELLS               (idx, 1)        = 0 ;

% Neutron energy grid:

NEUTRON_ERG_TOL           (idx, 1)        =  0.00000E+00 ;
NEUTRON_ERG_NE            (idx, 1)        = 235035 ;
NEUTRON_EMIN              (idx, 1)        =  1.00000E-11 ;
NEUTRON_EMAX              (idx, 1)        =  2.00000E+01 ;

% Unresolved resonance probability table sampling:

URES_DILU_CUT             (idx, 1)        =  1.00000E-09 ;
URES_EMIN                 (idx, 1)        =  2.25000E-03 ;
URES_EMAX                 (idx, 1)        =  1.49029E-01 ;
URES_AVAIL                (idx, 1)        = 2 ;
URES_USED                 (idx, 1)        = 2 ;

% Nuclides and reaction channels:

TOT_NUCLIDES              (idx, 1)        = 6 ;
TOT_TRANSPORT_NUCLIDES    (idx, 1)        = 6 ;
TOT_DOSIMETRY_NUCLIDES    (idx, 1)        = 0 ;
TOT_DECAY_NUCLIDES        (idx, 1)        = 0 ;
TOT_PHOTON_NUCLIDES       (idx, 1)        = 0 ;
TOT_REA_CHANNELS          (idx, 1)        = 159 ;
TOT_TRANSMU_REA           (idx, 1)        = 0 ;

% Neutron physics options:

USE_DELNU                 (idx, 1)        = 1 ;
USE_URES                  (idx, 1)        = 1 ;
USE_DBRC                  (idx, 1)        = 0 ;
IMPL_CAPT                 (idx, 1)        = 0 ;
IMPL_NXN                  (idx, 1)        = 1 ;
IMPL_FISS                 (idx, 1)        = 0 ;
DOPPLER_PREPROCESSOR      (idx, 1)        = 0 ;
TMS_MODE                  (idx, 1)        = 0 ;
SAMPLE_FISS               (idx, 1)        = 1 ;
SAMPLE_CAPT               (idx, 1)        = 1 ;
SAMPLE_SCATT              (idx, 1)        = 1 ;

% Energy deposition:

EDEP_MODE                 (idx, 1)        = 0 ;
EDEP_DELAYED              (idx, 1)        = 1 ;
EDEP_KEFF_CORR            (idx, 1)        = 1 ;
EDEP_LOCAL_EGD            (idx, 1)        = 0 ;
EDEP_COMP                 (idx, [1:   9]) = [ 0 0 0 0 0 0 0 0 0 ] ;
EDEP_CAPT_E               (idx, 1)        =  0.00000E+00 ;

% Radioactivity data:

TOT_ACTIVITY              (idx, 1)        =  2.28179E+12 ;
TOT_DECAY_HEAT            (idx, 1)        =  1.58321E+00 ;
TOT_SF_RATE               (idx, 1)        =  1.04144E+08 ;
ACTINIDE_ACTIVITY         (idx, 1)        =  2.28179E+12 ;
ACTINIDE_DECAY_HEAT       (idx, 1)        =  1.58321E+00 ;
FISSION_PRODUCT_ACTIVITY  (idx, 1)        =  0.00000E+00 ;
FISSION_PRODUCT_DECAY_HEAT(idx, 1)        =  0.00000E+00 ;
INHALATION_TOXICITY       (idx, 1)        =  1.84415E+07 ;
INGESTION_TOXICITY        (idx, 1)        =  1.03429E+05 ;
ACTINIDE_INH_TOX          (idx, 1)        =  1.84415E+07 ;
ACTINIDE_ING_TOX          (idx, 1)        =  1.03429E+05 ;
FISSION_PRODUCT_INH_TOX   (idx, 1)        =  0.00000E+00 ;
FISSION_PRODUCT_ING_TOX   (idx, 1)        =  0.00000E+00 ;
SR90_ACTIVITY             (idx, 1)        =  0.00000E+00 ;
TE132_ACTIVITY            (idx, 1)        =  0.00000E+00 ;
I131_ACTIVITY             (idx, 1)        =  0.00000E+00 ;
I132_ACTIVITY             (idx, 1)        =  0.00000E+00 ;
CS134_ACTIVITY            (idx, 1)        =  0.00000E+00 ;
CS137_ACTIVITY            (idx, 1)        =  0.00000E+00 ;
PHOTON_DECAY_SOURCE       (idx, [1:   2]) = [  5.93625E+11  1.00604E-02 ] ;
NEUTRON_DECAY_SOURCE      (idx, 1)        =  0.00000E+00 ;
ALPHA_DECAY_SOURCE        (idx, 1)        =  2.27624E+12 ;
ELECTRON_DECAY_SOURCE     (idx, 1)        =  1.16173E+12 ;

% Normalization coefficient:

NORM_COEF                 (idx, [1:   4]) = [  7.54449E+05 0.00014  0.00000E+00 0.0E+00 ];

% Analog reaction rate estimators:

CONVERSION_RATIO          (idx, [1:   2]) = [  4.39378E-01 0.00034 ];
U235_FISS                 (idx, [1:   4]) = [  2.98616E+10 0.00019  9.68369E-01 3.5E-05 ];
U238_FISS                 (idx, [1:   4]) = [  9.75423E+08 0.00111  3.16312E-02 0.00108 ];
U235_CAPT                 (idx, [1:   4]) = [  5.78687E+09 0.00045  1.29555E-01 0.00043 ];
U238_CAPT                 (idx, [1:   4]) = [  1.56635E+10 0.00033  3.50666E-01 0.00023 ];

% Neutron balance (particles/weight):

BALA_SRC_NEUTRON_SRC      (idx, [1:   2]) = [ 0 0.00000E+00 ] ;
BALA_SRC_NEUTRON_FISS     (idx, [1:   2]) = [ 64100292 6.40000E+07 ] ;
BALA_SRC_NEUTRON_NXN      (idx, [1:   2]) = [ 0 5.07427E+04 ] ;
BALA_SRC_NEUTRON_VR       (idx, [1:   2]) = [ 0 0.00000E+00 ] ;
BALA_SRC_NEUTRON_TOT      (idx, [1:   2]) = [ 64100292 6.40507E+07 ] ;

BALA_LOSS_NEUTRON_CAPT    (idx, [1:   2]) = [ 37920417 3.78916E+07 ] ;
BALA_LOSS_NEUTRON_FISS    (idx, [1:   2]) = [ 26179875 2.61591E+07 ] ;
BALA_LOSS_NEUTRON_LEAK    (idx, [1:   2]) = [ 0 0.00000E+00 ] ;
BALA_LOSS_NEUTRON_CUT     (idx, [1:   2]) = [ 0 0.00000E+00 ] ;
BALA_LOSS_NEUTRON_ERR     (idx, [1:   2]) = [ 0 0.00000E+00 ] ;
BALA_LOSS_NEUTRON_TOT     (idx, [1:   2]) = [ 64100292 6.40507E+07 ] ;

BALA_NEUTRON_DIFF         (idx, [1:   2]) = [ 0 -4.01586E-06 ] ;

% Normalized total reaction rates (neutrons):

TOT_POWER                 (idx, [1:   2]) = [  1.00000E+00 0.0E+00 ];
TOT_POWDENS               (idx, [1:   2]) = [  6.32672E-12 0.0E+00 ];
TOT_GENRATE               (idx, [1:   2]) = [  7.55283E+10 1.6E-06 ];
TOT_FISSRATE              (idx, [1:   2]) = [  3.08352E+10 1.6E-07 ];
TOT_CAPTRATE              (idx, [1:   2]) = [  4.46602E+10 6.8E-05 ];
TOT_ABSRATE               (idx, [1:   2]) = [  7.54954E+10 4.0E-05 ];
TOT_SRCRATE               (idx, [1:   2]) = [  7.54449E+10 0.00014 ];
TOT_FLUX                  (idx, [1:   2]) = [  1.94793E+11 0.00011 ];
TOT_PHOTON_PRODRATE       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
TOT_LEAKRATE              (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
ALBEDO_LEAKRATE           (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
TOT_LOSSRATE              (idx, [1:   2]) = [  7.54954E+10 4.0E-05 ];
TOT_CUTRATE               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
TOT_RR                    (idx, [1:   2]) = [  2.63919E+12 7.0E-05 ];
INI_FMASS                 (idx, 1)        =  1.58060E+05 ;
TOT_FMASS                 (idx, 1)        =  1.58060E+05 ;

% Six-factor formula:

SIX_FF_ETA                (idx, [1:   2]) = [  1.15492E+00 0.00014 ];
SIX_FF_F                  (idx, [1:   2]) = [  1.00000E+00 0.0E+00 ];
SIX_FF_P                  (idx, [1:   2]) = [  7.78113E-01 6.8E-05 ];
SIX_FF_EPSILON            (idx, [1:   2]) = [  1.11407E+00 7.0E-05 ];
SIX_FF_LF                 (idx, [1:   2]) = [  1.00000E+00 0.0E+00 ];
SIX_FF_LT                 (idx, [1:   2]) = [  1.00000E+00 0.0E+00 ];
SIX_FF_KINF               (idx, [1:   2]) = [  1.00117E+00 0.00014 ];
SIX_FF_KEFF               (idx, [1:   2]) = [  1.00117E+00 0.00014 ];

% Fission neutron and energy production:

NUBAR                     (idx, [1:   2]) = [  2.44942E+00 1.7E-06 ];
FISSE                     (idx, [1:   2]) = [  2.02415E+02 1.6E-07 ];

% Criticality eigenvalues:

ANA_KEFF                  (idx, [1:   6]) = [  1.00114E+00 0.00015  9.94483E-01 0.00015  6.68407E-03 0.00236 ];
IMP_KEFF                  (idx, [1:   2]) = [  1.00122E+00 4.0E-05 ];
COL_KEFF                  (idx, [1:   2]) = [  1.00112E+00 0.00014 ];
ABS_KEFF                  (idx, [1:   2]) = [  1.00122E+00 4.0E-05 ];
ABS_KINF                  (idx, [1:   2]) = [  1.00122E+00 4.0E-05 ];
GEOM_ALBEDO               (idx, [1:   6]) = [  1.00000E+00 0.0E+00  1.00000E+00 0.0E+00  1.00000E+00 0.0E+00 ];

% ALF (Average lethargy of neutrons causing fission):
% Based on E0 = 2.000000E+01 MeV

ANA_ALF                   (idx, [1:   2]) = [  1.91222E+01 4.0E-05 ];
IMP_ALF                   (idx, [1:   2]) = [  1.91216E+01 1.2E-05 ];

% EALF (Energy corresponding to average lethargy of neutrons causing fission):

ANA_EALF                  (idx, [1:   2]) = [  9.91860E-08 0.00076 ];
IMP_EALF                  (idx, [1:   2]) = [  9.92289E-08 0.00022 ];

% AFGE (Average energy of neutrons causing fission):

ANA_AFGE                  (idx, [1:   2]) = [  1.11676E-01 0.00119 ];
IMP_AFGE                  (idx, [1:   2]) = [  1.11682E-01 0.00029 ];

% Forward-weighted delayed neutron parameters:

PRECURSOR_GROUPS          (idx, 1)        = 6 ;
FWD_ANA_BETA_ZERO         (idx, [1:  14]) = [  6.84967E-03 0.00149  2.30137E-04 0.00819  1.19760E-03 0.00347  1.15999E-03 0.00374  2.64656E-03 0.00251  1.14106E-03 0.00354  4.74325E-04 0.00569 ];
FWD_ANA_LAMBDA            (idx, [1:  14]) = [  4.86122E-01 0.00213  1.33462E-02 3.4E-05  3.26669E-02 3.4E-05  1.20941E-01 1.8E-05  3.04429E-01 4.8E-05  8.56400E-01 7.9E-05  2.87604E+00 0.00012 ];

% Beta-eff using Meulekamp's method:

ADJ_MEULEKAMP_BETA_EFF    (idx, [1:  14]) = [  6.70425E-03 0.00219  2.24949E-04 0.01280  1.17336E-03 0.00512  1.14457E-03 0.00562  2.57819E-03 0.00373  1.11860E-03 0.00558  4.64583E-04 0.00873 ];
ADJ_MEULEKAMP_LAMBDA      (idx, [1:  14]) = [  4.86143E-01 0.00339  1.33465E-02 5.2E-05  3.26659E-02 5.2E-05  1.20941E-01 2.8E-05  3.04423E-01 6.9E-05  8.56382E-01 0.00012  2.87599E+00 0.00019 ];

% Adjoint weighted time constants using Nauchi's method:

IFP_CHAIN_LENGTH          (idx, 1)        = 15 ;
ADJ_NAUCHI_GEN_TIME       (idx, [1:   6]) = [  2.45514E-06 0.00152  2.45449E-06 0.00152  2.55184E-06 0.00338 ];
ADJ_NAUCHI_LIFETIME       (idx, [1:   6]) = [  2.45664E-06 0.00026  2.45599E-06 0.00026  2.55305E-06 0.00295 ];
ADJ_NAUCHI_BETA_EFF       (idx, [1:  14]) = [  6.67353E-03 0.00240  2.24824E-04 0.01357  1.16730E-03 0.00563  1.12670E-03 0.00601  2.58212E-03 0.00395  1.11082E-03 0.00591  4.61770E-04 0.00919 ];
ADJ_NAUCHI_LAMBDA         (idx, [1:  14]) = [  4.86073E-01 0.00358  1.33457E-02 5.3E-05  3.26656E-02 5.5E-05  1.20941E-01 3.0E-05  3.04439E-01 7.4E-05  8.56302E-01 0.00013  2.87626E+00 0.00020 ];

% Adjoint weighted time constants using IFP:

ADJ_IFP_GEN_TIME          (idx, [1:   6]) = [  2.45616E-06 0.00162  2.45545E-06 0.00162  2.55293E-06 0.00788 ];
ADJ_IFP_LIFETIME          (idx, [1:   6]) = [  2.45768E-06 0.00065  2.45698E-06 0.00065  2.55387E-06 0.00766 ];
ADJ_IFP_IMP_BETA_EFF      (idx, [1:  14]) = [  6.55972E-03 0.00740  2.30446E-04 0.04209  1.14812E-03 0.01866  1.09440E-03 0.01818  2.55620E-03 0.01214  1.09652E-03 0.01821  4.34027E-04 0.03023 ];
ADJ_IFP_IMP_LAMBDA        (idx, [1:  14]) = [  4.78063E-01 0.01073  1.33466E-02 0.00016  3.26641E-02 0.00018  1.20947E-01 0.00011  3.04437E-01 0.00023  8.56263E-01 0.00042  2.87575E+00 0.00062 ];
ADJ_IFP_ANA_BETA_EFF      (idx, [1:  14]) = [  6.57216E-03 0.00740  2.28497E-04 0.04051  1.15116E-03 0.01823  1.09511E-03 0.01778  2.56078E-03 0.01218  1.09999E-03 0.01810  4.36621E-04 0.02906 ];
ADJ_IFP_ANA_LAMBDA        (idx, [1:  14]) = [  4.79024E-01 0.01035  1.33466E-02 0.00016  3.26657E-02 0.00017  1.20940E-01 0.00010  3.04446E-01 0.00022  8.56460E-01 0.00042  2.87624E+00 0.00063 ];
ADJ_IFP_ROSSI_ALPHA       (idx, [1:   2]) = [ -2.67465E+03 0.00748 ];

% Adjoint weighted time constants using perturbation technique:

ADJ_PERT_GEN_TIME         (idx, [1:   2]) = [  2.45656E-06 0.00153 ];
ADJ_PERT_LIFETIME         (idx, [1:   2]) = [  2.45807E-06 0.00034 ];
ADJ_PERT_BETA_EFF         (idx, [1:   2]) = [  6.64716E-03 0.00396 ];
ADJ_PERT_ROSSI_ALPHA      (idx, [1:   2]) = [ -2.70958E+03 0.00422 ];

% Inverse neutron speed :

ANA_INV_SPD               (idx, [1:   2]) = [  8.20131E-07 0.00012 ];

% Analog slowing-down and thermal neutron lifetime (total/prompt/delayed):

ANA_SLOW_TIME             (idx, [1:   6]) = [  1.40721E-07 0.00010  1.40722E-07 0.00010  1.40533E-07 0.00122 ];
ANA_THERM_TIME            (idx, [1:   6]) = [  2.56938E-06 0.00014  2.56939E-06 0.00014  2.56803E-06 0.00164 ];
ANA_THERM_FRAC            (idx, [1:   6]) = [  7.78171E-01 6.8E-05  7.78104E-01 6.7E-05  7.87922E-01 0.00085 ];
ANA_DELAYED_EMTIME        (idx, [1:   2]) = [  1.07587E+01 0.00343 ];
ANA_MEAN_NCOL             (idx, [1:   4]) = [  3.49551E+01 8.0E-05  3.81356E+01 0.00012 ];

% Group constant generation:

GC_UNIVERSE_NAME          (idx, [1:   1]) = '0' ;

% Micro- and macro-group structures:

MICRO_NG                  (idx, 1)        = 70 ;
MICRO_E                   (idx, [1:  71]) = [  2.00000E+01  6.06550E+00  3.67900E+00  2.23100E+00  1.35300E+00  8.21000E-01  5.00000E-01  3.02500E-01  1.83000E-01  1.11000E-01  6.74300E-02  4.08500E-02  2.47800E-02  1.50300E-02  9.11800E-03  5.50000E-03  3.51910E-03  2.23945E-03  1.42510E-03  9.06898E-04  3.67262E-04  1.48728E-04  7.55014E-05  4.80520E-05  2.77000E-05  1.59680E-05  9.87700E-06  4.00000E-06  3.30000E-06  2.60000E-06  2.10000E-06  1.85500E-06  1.50000E-06  1.30000E-06  1.15000E-06  1.12300E-06  1.09700E-06  1.07100E-06  1.04500E-06  1.02000E-06  9.96000E-07  9.72000E-07  9.50000E-07  9.10000E-07  8.50000E-07  7.80000E-07  6.25000E-07  5.00000E-07  4.00000E-07  3.50000E-07  3.20000E-07  3.00000E-07  2.80000E-07  2.50000E-07  2.20000E-07  1.80000E-07  1.40000E-07  1.00000E-07  8.00000E-08  6.70000E-08  5.80000E-08  5.00000E-08  4.20000E-08  3.50000E-08  3.00000E-08  2.50000E-08  2.00000E-08  1.50000E-08  1.00000E-08  5.00000E-09  1.00000E-11 ];

MACRO_NG                  (idx, 1)        = 2 ;
MACRO_E                   (idx, [1:   3]) = [  1.00000E+37  6.25000E-07  0.00000E+00 ];

% Micro-group spectrum:

INF_MICRO_FLX             (idx, [1: 140]) = [  2.60727E+03 0.00091  9.85017E+03 0.00041  1.86451E+04 0.00025  1.92475E+04 0.00021  1.65119E+04 0.00019  1.51178E+04 0.00019  1.06860E+04 0.00018  8.87363E+03 0.00018  6.92206E+03 0.00018  5.72368E+03 0.00018  4.98349E+03 0.00018  4.48048E+03 0.00019  4.18192E+03 0.00018  3.99356E+03 0.00017  3.91653E+03 0.00019  3.39410E+03 0.00020  3.38675E+03 0.00020  3.35480E+03 0.00020  3.32331E+03 0.00019  6.56260E+03 0.00013  6.44606E+03 0.00014  4.72816E+03 0.00017  3.09309E+03 0.00020  3.63589E+03 0.00019  3.46956E+03 0.00019  3.12141E+03 0.00021  5.28162E+03 0.00016  1.17785E+03 0.00032  1.47581E+03 0.00030  1.33342E+03 0.00031  7.78001E+02 0.00040  1.34582E+03 0.00031  9.13579E+02 0.00040  7.86732E+02 0.00041  1.51337E+02 0.00088  1.50531E+02 0.00088  1.54054E+02 0.00082  1.58058E+02 0.00082  1.56926E+02 0.00086  1.53561E+02 0.00085  1.58708E+02 0.00086  1.49096E+02 0.00094  2.80892E+02 0.00066  4.48130E+02 0.00052  5.69198E+02 0.00049  1.49332E+03 0.00030  1.54410E+03 0.00030  1.57401E+03 0.00029  9.47969E+02 0.00037  6.40881E+02 0.00045  4.64374E+02 0.00049  5.06633E+02 0.00048  8.50145E+02 0.00039  1.01891E+03 0.00034  1.82611E+03 0.00029  2.95028E+03 0.00024  5.83031E+03 0.00021  5.23527E+03 0.00022  4.54834E+03 0.00023  3.89720E+03 0.00023  3.97716E+03 0.00022  4.46529E+03 0.00023  4.19970E+03 0.00022  3.10513E+03 0.00024  3.11247E+03 0.00024  2.95754E+03 0.00024  2.71987E+03 0.00025  2.22988E+03 0.00026  1.61167E+03 0.00029  6.06806E+02 0.00040 ];

% Integral parameters:

INF_KINF                  (idx, [1:   2]) = [  1.00112E+00 0.00014 ];

% Flux spectra in infinite geometry:

INF_FLX                   (idx, [1:   4]) = [  1.48908E+07 0.00015  4.58851E+06 3.6E-05 ];
INF_FISS_FLX              (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Reaction cross sections:

INF_TOT                   (idx, [1:   4]) = [  8.85736E+00 3.5E-05  2.87733E+01 2.1E-05 ];
INF_CAPT                  (idx, [1:   4]) = [  9.25740E-02 0.00017  6.72882E-01 3.7E-05 ];
INF_ABS                   (idx, [1:   4]) = [  1.12814E-01 0.00014  1.27921E+00 3.9E-05 ];
INF_FISS                  (idx, [1:   4]) = [  2.02398E-02 6.0E-05  6.06327E-01 4.2E-05 ];
INF_NSF                   (idx, [1:   4]) = [  5.19519E-02 6.4E-05  1.47744E+00 4.2E-05 ];
INF_NUBAR                 (idx, [1:   4]) = [  2.56682E+00 1.3E-05  2.43670E+00 0.0E+00 ];
INF_KAPPA                 (idx, [1:   4]) = [  2.03754E+02 9.1E-07  2.02270E+02 0.0E+00 ];
INF_INVV                  (idx, [1:   4]) = [  5.98958E-08 9.1E-05  3.28725E-06 3.7E-05 ];

% Total scattering cross sections:

INF_SCATT0                (idx, [1:   4]) = [  8.74454E+00 3.5E-05  2.74939E+01 2.5E-05 ];
INF_SCATT1                (idx, [1:   4]) = [  4.86196E+00 4.3E-05  6.49392E+00 7.4E-05 ];
INF_SCATT2                (idx, [1:   4]) = [  1.87822E+00 7.2E-05  1.29759E+00 0.00031 ];
INF_SCATT3                (idx, [1:   4]) = [  9.03126E-02 0.00128  3.59533E-01 0.00089 ];
INF_SCATT4                (idx, [1:   4]) = [ -2.54233E-01 0.00040 -1.96603E-01 0.00142 ];
INF_SCATT5                (idx, [1:   4]) = [ -1.02937E-02 0.00870  1.01653E-01 0.00250 ];
INF_SCATT6                (idx, [1:   4]) = [  9.91616E-02 0.00082 -2.93447E-01 0.00079 ];
INF_SCATT7                (idx, [1:   4]) = [  8.74118E-03 0.00876  5.70004E-02 0.00402 ];

% Total scattering production cross sections:

INF_SCATTP0               (idx, [1:   4]) = [  8.74494E+00 3.5E-05  2.74939E+01 2.5E-05 ];
INF_SCATTP1               (idx, [1:   4]) = [  4.86196E+00 4.3E-05  6.49392E+00 7.4E-05 ];
INF_SCATTP2               (idx, [1:   4]) = [  1.87822E+00 7.2E-05  1.29759E+00 0.00031 ];
INF_SCATTP3               (idx, [1:   4]) = [  9.03132E-02 0.00128  3.59533E-01 0.00089 ];
INF_SCATTP4               (idx, [1:   4]) = [ -2.54233E-01 0.00040 -1.96603E-01 0.00142 ];
INF_SCATTP5               (idx, [1:   4]) = [ -1.02943E-02 0.00870  1.01653E-01 0.00250 ];
INF_SCATTP6               (idx, [1:   4]) = [  9.91616E-02 0.00082 -2.93447E-01 0.00079 ];
INF_SCATTP7               (idx, [1:   4]) = [  8.74052E-03 0.00877  5.70004E-02 0.00402 ];

% Diffusion parameters:

INF_TRANSPXS              (idx, [1:   4]) = [  2.46292E+00 9.9E-05  1.86643E+01 4.6E-05 ];
INF_DIFFCOEF              (idx, [1:   4]) = [  1.35342E-01 9.9E-05  1.78594E-02 4.6E-05 ];

% Reduced absoption and removal:

INF_RABSXS                (idx, [1:   4]) = [  1.12412E-01 0.00014  1.27921E+00 3.9E-05 ];
INF_REMXS                 (idx, [1:   4]) = [  5.08523E-01 5.3E-05  1.28414E+00 0.00012 ];

% Poison cross sections:

INF_I135_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_XE135_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM147_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148M_YIELD          (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM149_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_SM149_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_I135_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_XE135_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM147_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148M_MICRO_ABS      (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM149_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_SM149_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_I135_MACRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_XE135_MACRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM147_MACRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148_MACRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM148M_MACRO_ABS      (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_PM149_MACRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_SM149_MACRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Poison universe-averaged densities:

I135_ADENS                (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
XE135_ADENS               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
PM147_ADENS               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
PM148_ADENS               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
PM148M_ADENS              (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
PM149_ADENS               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
SM149_ADENS               (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];

% Poison decay constants:

PM147_LAMBDA              (idx, 1)        =  8.37254E-09 ;
PM148_LAMBDA              (idx, 1)        =  1.49451E-06 ;
PM148M_LAMBDA             (idx, 1)        =  1.94297E-07 ;
PM149_LAMBDA              (idx, 1)        =  3.62737E-06 ;
I135_LAMBDA               (idx, 1)        =  2.93061E-05 ;
XE135_LAMBDA              (idx, 1)        =  2.10657E-05 ;
XE135M_LAMBDA             (idx, 1)        =  7.55556E-04 ;
I135_BR                   (idx, 1)        =  9.01450E-01 ;

% Fission spectra:

INF_CHIT                  (idx, [1:   4]) = [  1.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_CHIP                  (idx, [1:   4]) = [  1.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
INF_CHID                  (idx, [1:   4]) = [  1.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Scattering matrixes:

INF_S0                    (idx, [1:   8]) = [  8.34883E+00 3.5E-05  3.95701E-01 8.0E-05  4.76090E-03 0.00220  2.74891E+01 2.5E-05 ];
INF_S1                    (idx, [1:   8]) = [  4.74104E+00 4.4E-05  1.20914E-01 0.00021  3.04714E-03 0.00273  6.49087E+00 7.4E-05 ];
INF_S2                    (idx, [1:   8]) = [  1.91802E+00 6.9E-05 -3.98016E-02 0.00057  1.97070E-03 0.00324  1.29562E+00 0.00031 ];
INF_S3                    (idx, [1:   8]) = [  1.37191E-01 0.00082 -4.68786E-02 0.00040  1.02652E-03 0.00492  3.58506E-01 0.00089 ];
INF_S4                    (idx, [1:   8]) = [ -2.42662E-01 0.00041 -1.15710E-02 0.00139  3.32169E-04 0.01288 -1.96935E-01 0.00141 ];
INF_S5                    (idx, [1:   8]) = [ -1.44816E-02 0.00612  4.18798E-03 0.00355 -7.05946E-05 0.05263  1.01724E-01 0.00250 ];
INF_S6                    (idx, [1:   8]) = [  1.02590E-01 0.00077 -3.42831E-03 0.00404 -2.43833E-04 0.01398 -2.93203E-01 0.00079 ];
INF_S7                    (idx, [1:   8]) = [  1.49626E-02 0.00504 -6.22138E-03 0.00210 -2.88931E-04 0.01119  5.72893E-02 0.00400 ];

% Scattering production matrixes:

INF_SP0                   (idx, [1:   8]) = [  8.34924E+00 3.5E-05  3.95701E-01 8.0E-05  4.76090E-03 0.00220  2.74891E+01 2.5E-05 ];
INF_SP1                   (idx, [1:   8]) = [  4.74105E+00 4.4E-05  1.20914E-01 0.00021  3.04714E-03 0.00273  6.49087E+00 7.4E-05 ];
INF_SP2                   (idx, [1:   8]) = [  1.91802E+00 6.9E-05 -3.98016E-02 0.00057  1.97070E-03 0.00324  1.29562E+00 0.00031 ];
INF_SP3                   (idx, [1:   8]) = [  1.37192E-01 0.00082 -4.68786E-02 0.00040  1.02652E-03 0.00492  3.58506E-01 0.00089 ];
INF_SP4                   (idx, [1:   8]) = [ -2.42662E-01 0.00041 -1.15710E-02 0.00139  3.32169E-04 0.01288 -1.96935E-01 0.00141 ];
INF_SP5                   (idx, [1:   8]) = [ -1.44823E-02 0.00613  4.18798E-03 0.00355 -7.05946E-05 0.05263  1.01724E-01 0.00250 ];
INF_SP6                   (idx, [1:   8]) = [  1.02590E-01 0.00077 -3.42831E-03 0.00404 -2.43833E-04 0.01398 -2.93203E-01 0.00079 ];
INF_SP7                   (idx, [1:   8]) = [  1.49619E-02 0.00504 -6.22138E-03 0.00210 -2.88931E-04 0.01119  5.72893E-02 0.00400 ];

% Micro-group spectrum:

B1_MICRO_FLX              (idx, [1: 140]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Integral parameters:

B1_KINF                   (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
B1_KEFF                   (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
B1_B2                     (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];
B1_ERR                    (idx, [1:   2]) = [  0.00000E+00 0.0E+00 ];

% Critical spectra in infinite geometry:

B1_FLX                    (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_FISS_FLX               (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Reaction cross sections:

B1_TOT                    (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_CAPT                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_ABS                    (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_FISS                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_NSF                    (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_NUBAR                  (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_KAPPA                  (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_INVV                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Total scattering cross sections:

B1_SCATT0                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT1                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT2                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT3                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT4                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT5                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT6                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATT7                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Total scattering production cross sections:

B1_SCATTP0                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP1                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP2                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP3                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP4                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP5                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP6                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SCATTP7                (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Diffusion parameters:

B1_TRANSPXS               (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_DIFFCOEF               (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Reduced absoption and removal:

B1_RABSXS                 (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_REMXS                  (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Poison cross sections:

B1_I135_YIELD             (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_XE135_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM147_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM148_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM148M_YIELD           (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM149_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SM149_YIELD            (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_I135_MICRO_ABS         (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_XE135_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM147_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM148_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM148M_MICRO_ABS       (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_PM149_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SM149_MICRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_XE135_MACRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SM149_MACRO_ABS        (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Fission spectra:

B1_CHIT                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_CHIP                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_CHID                   (idx, [1:   4]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Scattering matrixes:

B1_S0                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S1                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S2                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S3                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S4                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S5                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S6                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_S7                     (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Scattering production matrixes:

B1_SP0                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP1                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP2                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP3                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP4                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP5                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP6                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];
B1_SP7                    (idx, [1:   8]) = [  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00  0.00000E+00 0.0E+00 ];

% Additional diffusion parameters:

CMM_TRANSPXS              (idx, [1:   4]) = [  2.86516E+00 0.00020  1.69522E+01 0.00060 ];
CMM_TRANSPXS_X            (idx, [1:   4]) = [  2.86554E+00 0.00029  1.69763E+01 0.00108 ];
CMM_TRANSPXS_Y            (idx, [1:   4]) = [  2.86460E+00 0.00030  1.69677E+01 0.00108 ];
CMM_TRANSPXS_Z            (idx, [1:   4]) = [  2.86559E+00 0.00028  1.69379E+01 0.00104 ];
CMM_DIFFCOEF              (idx, [1:   4]) = [  1.16343E-01 0.00020  1.96677E-02 0.00060 ];
CMM_DIFFCOEF_X            (idx, [1:   4]) = [  1.16331E-01 0.00029  1.96499E-02 0.00108 ];
CMM_DIFFCOEF_Y            (idx, [1:   4]) = [  1.16370E-01 0.00030  1.96598E-02 0.00108 ];
CMM_DIFFCOEF_Z            (idx, [1:   4]) = [  1.16329E-01 0.00028  1.96933E-02 0.00104 ];

% Delayed neutron parameters (Meulekamp method):

BETA_EFF                  (idx, [1:  14]) = [  6.70425E-03 0.00219  2.24949E-04 0.01280  1.17336E-03 0.00512  1.14457E-03 0.00562  2.57819E-03 0.00373  1.11860E-03 0.00558  4.64583E-04 0.00873 ];
LAMBDA                    (idx, [1:  14]) = [  4.86143E-01 0.00339  1.33465E-02 5.2E-05  3.26659E-02 5.2E-05  1.20941E-01 2.8E-05  3.04423E-01 6.9E-05  8.56382E-01 0.00012  2.87599E+00 0.00019 ];


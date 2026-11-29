//constante
float mu_0 = 1.256*pow(10,-6); //permitivité magnétique dans le vide
float mu_fe = 1; //permitivité magnétique du fer
float g = 9.81; //constante gravitationnelle

//paramètre de PID
float I_max = 2; //ampère A
float I_eq = 0; //ampère A

float prev_err = 0;
float err = I_eq-I_max;

float K_P = 1;
float K_I = 1;
float K_D = 1;

//capteur
float seuil = 600;
float z_eq = 0.030; //distance d'équilibre voulue en m
float B_ext = 540; // valeur en gauss

//paramètre bobine
int R_bob = 14; //Ohm 
int L_bob = 0;
float I_bob = I_max; //ampère A

int N_bob = 1000; //nbr de spire bobine
float r_bob = 0.02; //rayon de la bobine en m
float l_bob = 0.075; //longeur de la bobine en m

//paramètre objet
int B_0_obj = 245; //champs magnétique de l'objet en Gauss
float V_obj = 4030*pow(10,-9); //volume de l'objet en m3
float m_obj = 1*pow(10,-3); //masse de l'objet en g

//intervalle de temps de mesure
float dt = 0.02;

//borne arduino
int ENA = 6;
int IN1 = 7;
int IN2 = 8;

int det = A0;

//initialisation
void setup() {
  pinMode(det, INPUT);
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  Serial.begin(9600);
}

//boucle de rétroaction
void loop() {
  int res = analogRead(det);
  Serial.println(res);
  digitalWrite(IN1,HIGH);
  digitalWrite(IN2,LOW);
  error();
  reg_int_bob( PID() );
  bobine_c();
  save_error();
  delay(dt*1000);
}

//valeur du champs magnétique à la surface de la bobine en Gauss
int B_bob(){
  return (mu_0*mu_fe*I_bob*N_bob/l_bob)*pow(10,4);
}

/*valeur du champs magnétique au point M en fonction de l'intensité
int B_M(){
  return (mu_0*mu_fe*N_bob*I_bob*r_bob^2)/(2*d_eq^3);
}*/

//valeur du capteur
int sensor(){
  return analogRead(det);
}

//valeur du champs magnétique associer à l'objet de distance z en Gauss
int B_obj(){
  return abs(sensor()-B_ext-B_bob());
}

//valeur de la position de l'objet en mm fonction du champs magnétique en Gauss
float z_obj(int B){
  return pow(B/841,-1/4)-1.33;
}

//objet detecté
bool detect(){
  Serial.println(sensor()>seuil);
  return (sensor()>seuil);
}

//calcule l'erreur 
float error(){
  float c_err = z_obj(B_obj()) - z_eq;
  return(c_err);
}
//sauvegarde la valeur de l'erreur
void save_error(){
  prev_err = err;
}

//PID calcul la modulation
int PID(){
  int P = K_P*err;
  int I = K_I*dt*(err+prev_err);
  int D = K_D*(err-prev_err)/dt;
  return P+I+D;
}

//réglage de l'intensité en mA
float new_I(int z){
  return m_obj*g*pow(z,4) / (6*mu_0*pow(r_bob,2)*N_bob*B_0_obj*V_obj);
}

//regule l'intensité de la bobine
void reg_int_bob(float val){
  I_bob = I_bob + val;
  if (I_bob > I_max){
    I_bob = I_max;
  }else if (I_bob<0){
    I_bob = 0;
  }
  Serial.println(I_bob);
}

//règle l'intensité de la bobine
void bobine_c(){
  int pow = (I_bob/174)*10000 + 140;
  if (pow > 255){
    pow = 255;
  }else if (pow<140){
    pow = 140;
  }
  Serial.println(pow);
  analogWrite(ENA,pow);
}
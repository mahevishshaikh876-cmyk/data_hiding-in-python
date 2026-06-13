class test:
    __pri_variable=10
    _prot_variable=20
    pub_variable=30
    def show(self):
        print("private variable:",t1.__pri_variable)
        print("protected variable:",t1._prot_variable)
        print("public variable:",t1.pub_variable)
t1=test()
t1.show()
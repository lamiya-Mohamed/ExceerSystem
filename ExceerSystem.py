import matplotlib.pyplot as plt
print("Exceer - نظام إدارة الحوكمة والمخاطر واستمرارية الأعمال")
class ExceerSystem:
    def __init__(self):
        self.organizations = []
        self.training_courses = []
    def add_organization(self,org):
        self.organizations.append(org)
    def get_organization(self,org_id):
        for org in self.organizations:
         if org.id == org_id:
             return org
         else:
             return  None
    def add_training_course(self,course):
        self.training_courses.append(course)
    def get_training_course(self,course_id):
     for courses in self.training_courses:
         if courses.id  == course_id:
              return courses

         return None

class Organization():
    def __init__(self,id,name,location,manager_name):
        self.id = id
        self.name = name
        self.location = location
        self.manager_name = manager_name
        self.employees  = []
        self.risks  = []
        self.compliances = []
        self.bcp_plans = []
    def save_file(self):
        data =[
            "1,High,Open",
            "2,Low,Closed"
        ]
        file_manager = FileManager()
        file_manager.save("risks.csv", data)
    def add_employee(self,emp):
        self.employees.append(emp)
    def get_employee(self,emp_id):
        for emp in self.employees:
          if emp.id == emp_id:
             return emp
        return None
    def add_risk(self,risk):
        self.risks.append(risk)
    def update_risk_status(self,risk_id,new_status):
        for risk in self.risks:
         if risk.id == risk_id:
           risk.new_status(new_status)

    def generate_risk_report(self):
        report = {
            "High": 0,
            "Medium": 0,
            "Low": 0
        }

        for risk in self.risks:
            level = risk.get_level().strip().title()
            if level in report:
                report[level] += 1

        return report
    def add_compliance(self,policy):
        self.compliances.append(policy)
    def generate_compliance_report(self):
        total = len(self.compliances)
        sum_levels  =0
        for policy in  self.compliances:
         sum_levels += policy.compliance_level
        avg_compliance = sum_levels / total
        return avg_compliance
    def add_bcp(self,plan):
        self.bcp_plans.append(plan)
    def generate_bcp_readiness(self):
        ready =0
        for plan in self.bcp_plans:
          if plan.status == "Ready":
             ready +=1
        return  ready / len(self.bcp_plans)

class Employee:
    def __init__(self,id,name,role,performance_score):
        self.id = id
        self.name = name
        self.role = role
        self.performance_score = performance_score
        self.training_records = []
    def add_training(self,course_id):
        self.training_records.append(course_id)

class Risk:
    def __init__(self,id,title,type,level,description,response_plan,status):
        self.id = id
        self.title = title
        self.type = type
        self.level = level
        self.description = description
        self.response_plan = response_plan
        self.status = status
    def update_status(self,new_status):
        self.status = new_status
    def get_level(self):
        return self.level

class Compliance:
    def __init__(self,id,policy_name,department,compliance_level):
       self.id = id
       self.policy_name = policy_name
       self.department = department
       self.compliance_level = compliance_level
    def update_level(self,new_level):
        self.compliance_level = new_level

class BusinessContinuityPlan:
    def __init__(self,id,scenario,actions,owner,status):
        self.id = id
        self.scenario = scenario
        self.actions = actions
        self.owner = owner
        self.status = status
    def update_status(self,new_status):
        self.status  = new_status
class TrainingCourse:
    def __init__(self,id,title,duration):
        self.id = id
        self.title = title
        self.duration = duration
        self.task = []
    def add_task(self,task):
        self.task.append(task)
class FileManager:

   def save(self,filename, data):
       with open(filename,"w") as file:
        for row in data:
         file.write(row +"\n")
   def load(self,filename):
       with open(filename,"r") as file:
        data = file.read()
        return data
class AnalyticsDashboard:
    def plot_risk_levels(self,report):
        import matplotlib.pyplot as plt
        plt.figure(figsize=(7, 5))
        plt.bar(report.keys(),report.values())
        plt.ylim(0, max(risk_report.values()) + 1)
        plt.tight_layout()
        plt.xlabel(("المخاطر"))
        plt.ylabel("اشكالها")
        plt.title("توزيع مستويات المخاطر")
        plt.show()
    def plot_compliance(self,avg_compliance):
        plt.plot(avg_compliance)
        plt.show()
    def plot_bcp_readiness(self,readiness_ratio):
        plt.pie(readiness_ratio)
        plt.show()

system = ExceerSystem()
file_manager = FileManager()
dashboard = AnalyticsDashboard()
org = Organization(1, "Company A", "Cairo", "CEO")
system.add_organization(org)
org = system.get_organization(1)
org.add_risk(Risk(1, "Risk A", "Operational", "High", "", "", "Open"))
org.add_risk(Risk(2, "Risk B", "IT", "Low", "Operational", "", "Open"))
org.add_risk(Risk(3, "Risk C", "Finance", "Medium", "", "", "Open"))
org.add_risk(Risk(4, "Risk C", "Finance", "Medium", "", "", "Open"))

risk_report = org.generate_risk_report()
dashboard.plot_risk_levels(risk_report)

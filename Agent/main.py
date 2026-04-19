import csv

class ReflectionAgent:
    def __init__(self, file_path):
        self.nodes = {}
        self.state = {
            "answers": {},
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0, "neutral": 0},
            "axis3": {"self": 0, "others": 0}
        }
        self.load_tree(file_path)

    def load_tree(self, file_path):
        with open(file_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f, delimiter='\t')
            for row in reader:
                self.nodes[row["id"]] = row

    def get_children(self, parent_id):
        return [n for n in self.nodes.values() if n["parentId"] == parent_id]

    def apply_signal(self, signal):
        if not signal:
            return
        axis, value = signal.split(":")
        self.state[axis][value] += 1

    def dominant(self, axis):
        return max(self.state[axis], key=self.state[axis].get)

    def run(self):
        current = "START"

        while True:
            node = self.nodes[current]
            node_type = node["type"]
            text = node["text"]

            # interpolate answers
            for key, value in self.state["answers"].items():
                text = text.replace(f"{{{key}.answer}}", value)

            print("\n" + text)

            if node_type == "question":
                options = node["options"].split("|")
                for i, opt in enumerate(options):
                    print(f"{i+1}. {opt}")

                choice = int(input("Choose: ")) - 1
                answer = options[choice]
                self.state["answers"][node["id"]] = answer

                self.apply_signal(node["signal"])

                children = self.get_children(current)
                current = children[0]["id"]

            elif node_type == "decision":
                rules = node["options"].split(";")
                prev_answer = list(self.state["answers"].values())[-1]

                for rule in rules:
                    cond, target = rule.split(":")
                    values = cond.replace("answer=", "").split("|")
                    if prev_answer in values:
                        current = target
                        break

            elif node_type in ["reflection", "bridge"]:
                self.apply_signal(node["signal"])
                children = self.get_children(current)
                if node["target"]:
                    current = node["target"]
                else:
                    current = children[0]["id"]

                input("Press Enter to continue...")

            elif node_type == "summary":
                text = text.replace("{axis1.dominant}", self.dominant("axis1"))
                text = text.replace("{axis2.dominant}", self.dominant("axis2"))
                text = text.replace("{axis3.dominant}", self.dominant("axis3"))

                print("\n" + text)
                children = self.get_children(current)
                current = children[0]["id"]

            elif node_type == "end":
                print("\nSession complete.")
                break


if __name__ == "__main__":
    agent = ReflectionAgent("../tree/reflection-tree.tsv")
    agent.run()
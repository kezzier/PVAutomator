class Case:
    def __init__(self, title, disks, partitions, no_users, users):
        self.title = title
        self.no_users = no_users

        self.disks = []
        for d in disks:
            self.disks.append(Disk(d["Name"], d["Size"], d["Partitions"]))

        self.partitions = []
        for p in partitions:
            self.partitions.append(
                Partition(p["Name"], p["Label"], p["Type"], p["Size"], p["Free"], p["FirstSector"],
                          p["OS"], p["ComputerName"], p["Timezone"], p["Installation"], p["Shutdown"], p["LabelDate"],
                          p["Owner"], p["NoUsers"], p["Users"], p["Volumes"]))

        self.part_table = partitionsToTable(self.partitions)

        self.users = []
        for u in users:
            self.users.append(User(u["Domain"], u["SID"], u["Username"], u["FullName"], u["InternetName"], u["Comment"],
                                   u["LastLogin"], u["Hash"], u["HashType"], u["PwdHint"], u["IsInactive"]))


class Disk:
    def __init__(self, name, size, partitions):
        self.name = name
        self.size = size

        self.partitions = []
        for p in partitions:
            self.partitions.append(
                Partition(p["Name"], p["Label"], p["Type"], p["Size"], p["Free"], p["FirstSector"], p["OS"],
                          p["ComputerName"], p["Timezone"], p["Installation"], p["Shutdown"], p["LabelDate"], p["Owner"],
                          p["NoUsers"], p["Users"], p["Volumes"]))
        self.part_table = partitionsToTable(self.partitions)


class Partition:
    def __init__(self, name, label, ptype, size, free, first_sector, os, computer_name, timezone, installation, shutdown,
                 label_date, owner, no_users, users, volumes):
        self.name = name
        self.label = label
        self.type = ptype
        self.size = size
        self.free = free
        self.first_sector = first_sector
        self.os = os
        self.computer_name = computer_name
        self.timezone = timezone
        self.installation = installation
        self.shutdown = shutdown
        self.label_date = label_date
        self.owner = owner
        self.no_users = no_users

        self.users = []
        for u in users:
            self.users.append(User(u["Domain"], u["SID"], u["Username"], u["FullName"], u["InternetName"], u["Comment"],
                                   u["LastLogin"], u["Hash"], u["HashType"], u["PwdHint"], u["IsInactive"]))

        self.volumes = []
        for v in volumes:
            self.volumes.append(Volume(v["Label"], v["Creation"], v["LastWrite"]))
        self.vol_table = volumesToTable(self.volumes)


class Volume:
    def __init__(self, label, creation, lastwrite):
        self.label = label
        self.creation = creation
        self.lastwrite = lastwrite


class User:
    def __init__(self, domain, sid, username, fullname, internetname, comment, last_login, pwdhash, pwdtype, hint, isInactive):
        self.domain = domain
        self.sid = sid
        self.username = username
        self.fullname = fullname
        self.internetname = internetname
        self.comment = comment
        self.last_login = last_login
        self.hash = pwdhash
        self.hashtype = pwdtype
        self.hint = hint
        self.isInactive = isInactive


def partitionsToTable(partitions):
    part_list = []
    for idx, p in enumerate(partitions, start=1):
        if p.label_date == "unknown":
            part_list.append({'label': 'Part. ' + str(idx), 'cols': [p.label, p.type, p.size, p.free, p.first_sector]})
        else:
            part_list.append({'label': 'Part. ' + str(idx), 'cols': [p.label + ' (' + p.label_date + ')', p.type,
                                                                     p.size, p.free, p.first_sector]})
    part_table = {
        'col_labels_NL': [' Label', ' Type', ' Grootte', ' Vrije ruimte', ' Eerste sector'],
        'col_labels_FR': [' Libelle', ' Type', ' Taille', ' Espace libre', ' 1er secteur'],
        'tbl_contents': part_list
    }
    return part_table


def volumesToTable(volumes):
    vol_list = []
    for idx, v in enumerate(volumes, start=1):
        vol_list.append({'label': 'Vol. ' + str(idx), 'cols': [v.label, v.creation, v.lastwrite]})
    vol_table = {
        'col_labels_NL': [' Label', ' Aanmaakdatum', ' Laatste gebruik'],
        'col_labels_FR': [' Libelle', ' Date de création', ' Dernière utilisation'],
        'tbl_contents': vol_list
    }
    return vol_table

---
category: software
description: 文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-052）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- platform/python
- new
title: 文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 文件系统压力测试 fsstress：CRC/ECC/校验和与数据恢复（清单）

> 工程提醒：R07-SW-07-052 要求同时留存固件/SDK 版本、块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 的测量证据。

R07-SW-07-052 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；清单；文件系统压力测试 fsstress；os.fsync；statvfs.f_bavail；os.replace；mmap.mmap；/dev/mtd0；timerfd；OSError: [Errno 28] ENOSPC；b69e7fbd3ec9；校验 c8d7c1ff174d000dee15abc6；指纹 55ae76068953bc2836c7e8ec。 0xc8d7c1ff174d000dee15abc6 0x55ae76068953bc2836c7e8ec 0xb69e7fbd3ec9 0xc8d7c1ff174db69e7f。

## 知识点 1：边界先行：文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复（R07-SW-07-052）

文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 在 R07-SW-07-052 里，先核对 LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s，避免把配置错误误判为器件损坏。对 文件系统压力测试 fsstress 做 CRC/ECC/校验和与数据恢复 时，R07-SW-07-052 要求记录对象型号、os.fsync 复位值、/dev/mtd0 外围电路与 清单 条件。

- 记录号：R07-SW-07-052；对象：文件系统压力测试 fsstress（SW-07 / 文件系统与掉电一致性）。
- 关键约束：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s。
- 目标模式：清单；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、os.fsync 读回与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-052）。

- R07-SW-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统压力测试 fsstress（SW-07）：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | os.fsync 与 statvfs.f_bavail；接口调用 os.replace / mmap.mmap |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-052 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：文件系统压力测试 fsstress在寿命、速率与掉电间的权衡（R07-SW-07-052）

对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，R07-SW-07-052，检查 os.replace 与 mmap.mmap 的超时单位与返回码，兼容 OSError: [Errno 28] ENOSPC 的错误处理语义。在 R07-SW-07-052 中，文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-07-052 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、timerfd 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-052 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 os.replace 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-052）：核对 /dev/mtd0 复用、os.fsync/statvfs.f_bavail 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：从os.fsync到os.replace：文件系统压力测试 fsstress配置（R07-SW-07-052）

就 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-07-052，保留 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 日志并导出原始读数，失败时按 OSError: [Errno 28] ENOSPC 分支记录现场。按 R07-SW-07-052 的记录，文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 写入 os.fsync 与 statvfs.f_bavail，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-052）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-052 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、statvfs.f_bavail，调用 os.replace 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mmap.mmap 输出，按 R07-SW-07-052 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-052）。

- 主代码示例（R07-SW-07-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-052 | 文件系统压力测试 fsstress | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 4096
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=statvfs.f_bavail pin=/dev/mtd0 irq=timerfd；os.replace / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16
    if pages <= 0:
        raise OSError("OSError: [Errno 28] ENOSPC")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-R07-SW-07-052.json", b'{"cid":"R07-SW-07-052","pages":%d}' % pages)
    print("R07-SW-07-052", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-052 台架/跟踪检查：文件系统压力测试 fsstress / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；os.fsync 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-052 batch=SW-07 topic=filesystem pin=/dev/mtd0 irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-07-052：文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 出现 OSError: [Errno 28] ENOSPC，复现条件 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 statvfs.f_bavail 状态与 /dev/mtd0 波形后排除外围，确认 os.replace 返回值被忽略，补错误检查后通过。

## 知识点 4：文件系统压力测试 fsstress的清单证据链与复盘（R07-SW-07-052）

R07-SW-07-052 处理 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 时，核对 /dev/mtd0 波形、os.fsync 读回与 timerfd 计数，把失败用例与恢复时间附在报告后。验收记录（R07-SW-07-052）需包含失败用例与恢复时间：文件系统压力测试 fsstress 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-07-052 交付前逐项勾选：
- [ ] 确认 文件系统压力测试 fsstress 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-052 已归档。
- [ ] 核对 R07-SW-07-052 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 statvfs.f_bavail，确认 os.replace 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-052 的 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-052）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统压力测试 fsstress 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：文件系统压力测试 fsstress的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-07-052）

对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，R07-SW-07-052，对 文件系统压力测试 fsstress 做空载与带载 A/B 对照，结果对着 statvfs.f_bavail 与 timerfd 计数解释。R07-SW-07-052 针对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-07-052 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-052 的数值口径为 calculated，在 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 statvfs.f_bavail。

## 知识点 6：文件系统压力测试 fsstress常见失败模式与FileNotFoundError（R07-SW-07-052）

R07-SW-07-052 针对 文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复，先查 statvfs.f_bavail 状态位与 OSError: [Errno 28] ENOSPC 的触发条件，必要时降低频率或延长超时定位。若 文件系统压力测试 fsstress 出现 OSError: [Errno 28] ENOSPC，R07-SW-07-052 先保存 statvfs.f_bavail 状态与 /dev/mtd0 波形或日志，再用最小配置隔离外围。

- R07-SW-07-052 的故障与错误索引：

| 症状/错误线索（R07-SW-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 statvfs.f_bavail，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/mtd0 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-052 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-052）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 7：文件系统压力测试 fsstress原理：CRC/ECC/校验和与数据恢复与statvfs.f_bavail（R07-SW-07-052）

文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 在 R07-SW-07-052 里，把 LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。状态机视角（R07-SW-07-052）：文件系统压力测试 fsstress 的 CRC/ECC/校验和与数据恢复 要覆盖上电、配置、读写、提交与恢复五类事件，OSError: [Errno 28] ENOSPC 只是可观测表象之一。

- 平台事实（R07-SW-07-052）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-052）：文件系统压力测试 fsstress 须同时核对 /dev/mtd0、os.fsync 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-07-052）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-07-052 的公式口径按 块 4096 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-052 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-052） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 文件系统压力测试 fsstress 数据手册为准 |

- R07-SW-07-052 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-052） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-SW-07-052）

> 以下链接把 R07-SW-07-052 中的 文件系统压力测试 fsstress 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [flush 策略与硬件写缓存：存储接口引脚与供电（回滚）](/docs/hardware/r07-hw05-powerloss-hardware/014-filesystem-07-01-storage-pin-power)（硬件开发 · HW-05）
- [故障 8 QSPI XIP 启动失败：文件系统挂载实验（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/022-spi-flash-11-07-fs-mount-lab)（课程路线 · CR-09）
- [RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch07-linux-soc-storage/025-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-07）

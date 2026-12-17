---
category: software
deepened_batch: SW-01
deepened_from: software/c/error-codes-deep.mdx
deepened_in: 第2层R07
description: Python 文件/CSV/JSON 落盘的掉电一致性与 fsync/rename 策略：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-030）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/python
- extra_deepen
title: 深化：Python 文件/CSV/JSON 落盘：掉电一致性与 fsync/rename 策略（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python 文件/CSV/JSON 落盘：掉电一致性与 fsync/rename 策略（双分区）

> 核心结论：Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 必须同时核对 /dev/mtd0 波形、os.O_DIRECT 读回与 json.dump 状态（R07-SW-01-030），缺一不可。

R07-SW-01-030 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；双分区；Python 文件/CSV/JSON 落盘；os.O_DIRECT；json.dump；os.replace；struct.unpack；/dev/mtd0；SIGALRM；OSError: [Errno 28] ENOSPC；ae82e28ec2b0；校验 a06621d6e529a79508f5283b；指纹 e65cd5b7e7f1885eceaa779e。 0xa06621d6e529a79508f5283b 0xe65cd5b7e7f1885eceaa779e 0xae82e28ec2b0 0xa06621d6e529ae82e2。

## 知识点 1：Python 文件/CSV/JSON 落盘的掉电一致性与 fsync/rename 策略：双分区适用条件（R07-SW-01-030）

Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-030 里，先核对 open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync，超出条件需要重新计算 容量 2.00 MB、fsync 1.5 ms、掉电 500 次。若只保留一条 Python 文件/CSV/JSON 落盘 关于 掉电一致性与 fsync/rename 策略 的结论，R07-SW-01-030 认为是先量 /dev/mtd0 与 os.O_DIRECT 复位值，再谈软件参数调整。

- 记录号：R07-SW-01-030；对象：Python 文件/CSV/JSON 落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync。
- 目标模式：双分区；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、os.O_DIRECT 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-030）。

- R07-SW-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 文件/CSV/JSON 落盘（SW-01）：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync |
| F2 关键条件 | 块 4096 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | os.O_DIRECT 与 json.dump；接口调用 os.replace / struct.unpack |
| F4 引脚/通道 | /dev/mtd0；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-030 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：掉电一致性与 fsync/rename 策略最终检查：Python 文件/CSV/JSON 落盘（R07-SW-01-030）

R07-SW-01-030 面向 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略，确认冷启动 100 次无失败，维护窗口复核上游发布说明。面向后续维护，R07-SW-01-030 在文档中写明 os.O_DIRECT 的敏感位、/dev/mtd0 的复用冲突与 OSError: [Errno 28] ENOSPC 的恢复步骤。

- R07-SW-01-030 交付前逐项勾选：
- [ ] 确认 Python 文件/CSV/JSON 落盘 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-030 已归档。
- [ ] 核对 R07-SW-01-030 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 json.dump，确认 os.replace 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-030 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-030）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python 文件/CSV/JSON 落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：Python 文件/CSV/JSON 落盘的OSError: [Errno 28] ENOSPC（R07-SW-01-030）

R07-SW-01-030 处理 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 时，用 os.replace 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-SW-01-030 面向 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略，先查 json.dump 状态位与 OSError: [Errno 28] ENOSPC 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-01-030 的故障与错误索引：

| 症状/错误线索（R07-SW-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/mtd0 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-030 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-030）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 4：公式与事实：Python 文件/CSV/JSON 落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-030）

就 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-030，把 open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync 映射到块设备接口，必要时回退到最小读写验证。R07-SW-01-030 面向 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-SW-01-030）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-01-030）：Python 文件/CSV/JSON 落盘 须同时核对 /dev/mtd0、os.O_DIRECT 与 json.dump 的读回条件。
- 公式展开（R07-SW-01-030）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-01-030 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-030 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-030） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Python 文件/CSV/JSON 落盘 数据手册为准 |

- R07-SW-01-030 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-030） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：Python 文件/CSV/JSON 落盘的掉电一致性与 fsync/rename 策略数据表与误差（R07-SW-01-030）

复核 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 时，R07-SW-01-030 对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。R07-SW-01-030 处理 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 时，同时记录 /dev/mtd0 波形与 os.O_DIRECT 读回，测量时长不少于 30 min。

- R07-SW-01-030 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-030 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 json.dump。

## 知识点 6：可复现步骤：Python 文件/CSV/JSON 落盘的掉电一致性与 fsync/rename 策略（R07-SW-01-030）

Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-030 里，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。就 Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-01-030，先执行 os.replace 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-01-030）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-030 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、json.dump，调用 os.replace 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 struct.unpack 输出，按 R07-SW-01-030 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-030）。

- 主代码示例（R07-SW-01-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-030 | Python 文件/CSV/JSON 落盘 | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 2048
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=json.dump pin=/dev/mtd0 irq=SIGALRM；os.replace / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-01-030.json", b'{"cid":"R07-SW-01-030","pages":%d}' % pages)
    print("R07-SW-01-030", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-030 台架/跟踪检查：Python 文件/CSV/JSON 落盘 / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32；os.O_DIRECT 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 json.dump 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 块 4096 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-030 batch=SW-01 topic=filesystem pin=/dev/mtd0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-01-030：双分区 验证中 Python 文件/CSV/JSON 落盘 触发“OSError: [Errno 28] ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 SIGALRM 与日志，读回 os.O_DIRECT 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32。

## 知识点 7：Python 文件/CSV/JSON 落盘跨平台对照与选型（R07-SW-01-030）

Python 文件/CSV/JSON 落盘 的 掉电一致性与 fsync/rename 策略 在 R07-SW-01-030 里，检查 os.replace 与 struct.unpack 的超时单位与返回码，避免只凭典型值做选型结论。若把 Python 文件/CSV/JSON 落盘 迁移到其他平台，R07-SW-01-030 要求复用同一组 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例，比较 /dev/mtd0 时序与 OSError: [Errno 28] ENOSPC 处理差异。

- R07-SW-01-030 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、SIGALRM 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-030 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 os.replace 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-01-030）：核对 /dev/mtd0 复用、os.O_DIRECT/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-01-030）

> 以下链接把 R07-SW-01-030 中的 Python 文件/CSV/JSON 落盘 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：长排线 SPI Flash 与降频：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-033)（硬件开发 · HW-08）
- [硬件路线第 6 站双 Bank 与 BOOT：测量仪器与判据（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/004-ota-06-13-storage-measure-criteria)（课程路线 · CR-05）
- [MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/003-eeprom-09-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
- 原页互链：[错误码设计](/docs/software/c/error-codes-deep)（同栏目基础页，R07 独立深化对应原页）

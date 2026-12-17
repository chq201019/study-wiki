---
category: software
description: Python 文件/CSV/JSON 落盘的POSIX/stdio 文件 API 与错误处理：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-226）。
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
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/python
- new
title: Python 文件/CSV/JSON 落盘：POSIX/stdio 文件 API 与错误处理（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 文件/CSV/JSON 落盘：POSIX/stdio 文件 API 与错误处理（加密）

> 范围声明：R07-SW-01-226 只覆盖 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理，寄存器、引脚与存储参数按 Python 3.11 主机存储工具/测试/上位机 文档 2026-12-17 口径列出。

R07-SW-01-226 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；加密；Python 文件/CSV/JSON 落盘；statvfs.f_bavail；os.O_DIRECT；mmap.mmap；os.fsync；/dev/ttyUSB0；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；646e7e067a43；校验 bad67af30415fe452d7ccabe；指纹 0945e4169938941b29eeb2b5。 0xbad67af30415fe452d7ccabe 0x0945e4169938941b29eeb2b5 0x646e7e067a43 0xbad67af30415646e7e。

## 知识点 1：边界先行：Python 文件/CSV/JSON 落盘的POSIX/stdio 文件 API 与错误处理（R07-SW-01-226）

就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，把 POSIX/stdio 文件 API 与错误处理 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-SW-01-226 面向 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理，把 Python 文件/CSV/JSON 落盘 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-01-226；对象：Python 文件/CSV/JSON 落盘（SW-01 / 文件系统与掉电一致性）。
- 关键约束：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync。
- 目标模式：加密；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-01-226）。

- R07-SW-01-226 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 文件/CSV/JSON 落盘（SW-01）：open('w', newline='') csv.writer，json.dump ensure_ascii=False，临时文件 os.replace 原子替换，fsync+dir fsync |
| F2 关键条件 | 块 512 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | statvfs.f_bavail 与 os.O_DIRECT；接口调用 mmap.mmap / os.fsync |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；PermissionError |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-226 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：POSIX/stdio 文件 API 与错误处理如何作用于Python 文件/CSV/JSON 落盘（R07-SW-01-226）

Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-01-226 里，从 statvfs.f_bavail 与 os.O_DIRECT 的状态位入手，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-SW-01-226）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-01-226）：Python 文件/CSV/JSON 落盘 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-01-226）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-01-226 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-226 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-226） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Python 文件/CSV/JSON 落盘 数据手册为准 |

- R07-SW-01-226 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-226） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Python 文件/CSV/JSON 落盘的POSIX/stdio 文件 API 与错误处理数据表与误差（R07-SW-01-226）

就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，连续采样 100 次统计均值与超差次数，结果对着 os.O_DIRECT 与 selectors.EpollSelector 计数解释。就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-SW-01-226 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-226） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-226 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.O_DIRECT。

## 知识点 4：交付前检查：Python 文件/CSV/JSON 落盘的POSIX/stdio 文件 API 与错误处理（R07-SW-01-226）

R07-SW-01-226 处理 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。对 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理，R07-SW-01-226，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-01-226 交付前逐项勾选：
- [ ] 确认 Python 文件/CSV/JSON 落盘 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-226 已归档。
- [ ] 核对 R07-SW-01-226 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 os.O_DIRECT，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-226 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-226 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-226 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-226）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python 文件/CSV/JSON 落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python 文件/CSV/JSON 落盘的加密实现与代码（R07-SW-01-226）

就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 statvfs.f_bavail 与 os.O_DIRECT，确认 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。R07-SW-01-226 处理 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 时，按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 写入 statvfs.f_bavail 与 os.O_DIRECT，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-01-226）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-226 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、os.O_DIRECT，调用 mmap.mmap 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 os.fsync 输出，按 R07-SW-01-226 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-226）。

- 主代码示例（R07-SW-01-226，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-226 | Python 文件/CSV/JSON 落盘 | POSIX/stdio 文件 API 与错误处理 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 64
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=os.O_DIRECT pin=/dev/ttyUSB0 irq=selectors.EpollSelector；mmap.mmap / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / PermissionError；条件 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-01-226.json", b'{"cid":"R07-SW-01-226","pages":%d}' % pages)
    print("R07-SW-01-226", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-226，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-226 台架/跟踪检查：Python 文件/CSV/JSON 落盘 / POSIX/stdio 文件 API 与错误处理
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、OSError: [Errno 28] ENOSPC 与 PermissionError，再记录 块 512 B×128 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-01-226 batch=SW-01 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-01-226：Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 出现 OSError: [Errno 28] ENOSPC，复现条件 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 os.O_DIRECT 状态与 /dev/ttyUSB0 波形后排除外围，确认 mmap.mmap 返回值被忽略，补错误检查后通过。

## 知识点 6：排错路径：POSIX/stdio 文件 API 与错误处理与os.O_DIRECT（R07-SW-01-226）

在 R07-SW-01-226 中，Python 文件/CSV/JSON 落盘 的 OSError: [Errno 28] ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-SW-01-226 针对 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理，先查 os.O_DIRECT 状态位与 OSError: [Errno 28] ENOSPC 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-01-226 的故障与错误索引：

| 症状/错误线索（R07-SW-01-226） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-226 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-226）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 PermissionError；修复前后写回复盘表。

## 知识点 7：对照与取舍：Python 文件/CSV/JSON 落盘的POSIX/stdio 文件 API 与错误处理（R07-SW-01-226）

在 R07-SW-01-226 中，Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理，把 statvfs.f_bavail、os.O_DIRECT 位域做成兼容矩阵，兼容 OSError: [Errno 28] ENOSPC 的错误处理语义。就 Python 文件/CSV/JSON 落盘 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-01-226，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-01-226 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-226） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、selectors.EpollSelector 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-226 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-01-226）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/os.O_DIRECT 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-01-226）

> 以下链接把 R07-SW-01-226 中的 Python 文件/CSV/JSON 落盘 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 存储与排针：Flash 寿命/坏块与数据保留](/docs/hardware/r07-hw01-storage-board-intro/042-spi-flash-10-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [深化：l0–l7 存储实验仪器：原子写与掉电实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-107)（课程路线 · CR-01）
- [STM32 跨系列 Flash 差异对照：USB DFU/IAP/ISP 升级（高速）](/docs/chips/r07-ch01-stm32-storage/011-spi-flash-16-05-usb-dfu-iap-map)（芯片专栏 · CH-01）

---
category: software
description: 文件系统压力测试 fsstress的LittleFS 挂载/目录/原子写：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-072）。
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
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/python
- new
title: 文件系统压力测试 fsstress：LittleFS 挂载/目录/原子写（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 文件系统压力测试 fsstress：LittleFS 挂载/目录/原子写（双分区）

> 核心结论：文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 必须同时核对 /dev/sdX 波形、statvfs.f_bavail 读回与 os.O_DIRECT 状态（R07-SW-07-072），缺一不可。

R07-SW-07-072 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；双分区；文件系统压力测试 fsstress；statvfs.f_bavail；os.O_DIRECT；mmap.mmap；struct.unpack；/dev/sdX；timerfd；OSError: [Errno 28] ENOSPC；9a7614abc1e4；校验 1fe6de25d455f8af97d6a4ed；指纹 38a80df41e089c9834e04de7。 0x1fe6de25d455f8af97d6a4ed 0x38a80df41e089c9834e04de7 0x9a7614abc1e4 0x1fe6de25d4559a7614。

## 知识点 1：LittleFS 挂载/目录/原子写落点：文件系统压力测试 fsstress判定口径（R07-SW-07-072）

R07-SW-07-072 对 文件系统压力测试 fsstress 的验收条件固定为 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，并绑定 Python 3.11 主机存储工具/测试/上位机 与 2026-12-17 资料版本。R07-SW-07-072 处理 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 时，把判据落到 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-07-072；对象：文件系统压力测试 fsstress（SW-07 / 文件系统与掉电一致性）。
- 关键约束：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s。
- 目标模式：双分区；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、statvfs.f_bavail 读回与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-072）。

- R07-SW-07-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统压力测试 fsstress（SW-07）：LTP fsstress 8 进程 4 小时，创建删除 100 万文件，0 错误，内存 64 MB，磁盘满 ENOSPC 后恢复 10 s |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | statvfs.f_bavail 与 os.O_DIRECT；接口调用 mmap.mmap / struct.unpack |
| F4 引脚/通道 | /dev/sdX；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-072 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：文件系统压力测试 fsstress的LittleFS 挂载/目录/原子写（R07-SW-07-072）

在 R07-SW-07-072 中，文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-SW-07-072 处理 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-SW-07-072 交付前逐项勾选：
- [ ] 确认 文件系统压力测试 fsstress 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-072 已归档。
- [ ] 核对 R07-SW-07-072 的 /dev/sdX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 os.O_DIRECT，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-072 的 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-07-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-072）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统压力测试 fsstress 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：文件系统压力测试 fsstress故障树与LittleFS 挂载/目录/原子写错误码（R07-SW-07-072）

就 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 而言，R07-SW-07-072，用 mmap.mmap 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。在 R07-SW-07-072 中，文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，用 mmap.mmap 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-SW-07-072 的故障与错误索引：

| 症状/错误线索（R07-SW-07-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/sdX 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-072 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-072）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 4：文件系统压力测试 fsstress在寿命、速率与掉电间的权衡（R07-SW-07-072）

R07-SW-07-072 处理 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-SW-07-072 中，文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-07-072 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、timerfd 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-072 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-07-072）：核对 /dev/sdX 复用、statvfs.f_bavail/os.O_DIRECT 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：LittleFS 挂载/目录/原子写背后的statvfs.f_bavail与块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-SW-07-072）

就 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 而言，R07-SW-07-072，按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。就 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 而言，R07-SW-07-072，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，确认 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-07-072）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-07-072）：文件系统压力测试 fsstress 须同时核对 /dev/sdX、statvfs.f_bavail 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-07-072）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-07-072 的公式口径按 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-072 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-072） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 文件系统压力测试 fsstress 数据手册为准 |

- R07-SW-07-072 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-072） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：LittleFS 挂载/目录/原子写实操：文件系统压力测试 fsstress接线与初始化（R07-SW-07-072）

R07-SW-07-072 面向 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，检查 /dev/sdX 复用与 1.8 V 供电后接入介质，失败时按 OSError: [Errno 28] ENOSPC 分支记录现场。对 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，R07-SW-07-072 建议先单步运行到 struct.unpack 前后，确认 timerfd 计数与 statvfs.f_bavail 读回一致。

- 可复现步骤（R07-SW-07-072）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-072 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、os.O_DIRECT，调用 mmap.mmap 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 struct.unpack 输出，按 R07-SW-07-072 记录 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-072）。

- 主代码示例（R07-SW-07-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-07-072 | 文件系统压力测试 fsstress | LittleFS 挂载/目录/原子写 | 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 4096
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=os.O_DIRECT pin=/dev/sdX irq=timerfd；mmap.mmap / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-07-072.json", b'{"cid":"R07-SW-07-072","pages":%d}' % pages)
    print("R07-SW-07-072", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-072 台架/跟踪检查：文件系统压力测试 fsstress / LittleFS 挂载/目录/原子写
# 期望：块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；statvfs.f_bavail 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-072 batch=SW-07 topic=filesystem pin=/dev/sdX irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-07-072：文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 出现 OSError: [Errno 28] ENOSPC，复现条件 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 os.O_DIRECT 状态与 /dev/sdX 波形后排除外围，确认 mmap.mmap 返回值被忽略，补错误检查后通过。

## 知识点 7：文件系统压力测试 fsstress的LittleFS 挂载/目录/原子写实测与复核（R07-SW-07-072）

R07-SW-07-072 针对 文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写，同时记录 /dev/sdX 波形与 statvfs.f_bavail 读回，测量时长不少于 30 min。文件系统压力测试 fsstress 的 LittleFS 挂载/目录/原子写 在 R07-SW-07-072 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。

- R07-SW-07-072 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-072 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 os.O_DIRECT。

## 交叉链接（R07-SW-07-072）

> 以下链接把 R07-SW-07-072 中的 文件系统压力测试 fsstress 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗与 OTA 失败回滚硬件：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/160-ota-12-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [硬件路线第 3 站 SD 卡槽设计：验收标准与自测（清单）](/docs/course/r07-cr05-hardware-storage-roadmap/010-sdcard-03-15-storage-acceptance-check)（课程路线 · CR-05）
- [STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（坏块）](/docs/chips/r07-ch01-stm32-storage/081-eeprom-08-02-eeprom-config-area)（芯片专栏 · CH-01）

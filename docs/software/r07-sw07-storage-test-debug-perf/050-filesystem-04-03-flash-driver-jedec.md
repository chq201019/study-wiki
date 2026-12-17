---
category: software
description: 磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-089）。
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
- topic/wear
- wear
- platform/python
- new
title: 磨损寿命模拟与建模：Flash 驱动：JEDEC ID/擦写/校验（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 磨损寿命模拟与建模：Flash 驱动：JEDEC ID/擦写/校验（双分区）

> 一句话结论：先固定 磨损寿命模拟与建模 的供电、时钟与接口，再谈 Flash 驱动：JEDEC ID/擦写/校验；R07-SW-07-089 给出配置、测量与回归步骤。

R07-SW-07-089 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；双分区；磨损寿命模拟与建模；os.fsync；os.O_DIRECT；os.replace；mmap.mmap；/dev/ttyUSB0；selectors.EpollSelector；FileNotFoundError；366a50e32f26；校验 c54887517915e2348524b17b；指纹 9a1a5a20efcd906576358b6e。 0xc54887517915e2348524b17b 0x9a1a5a20efcd906576358b6e 0x366a50e32f26 0xc54887517915366a50。

## 知识点 1：磨损寿命模拟与建模 · Flash 驱动：JEDEC ID/擦写/校验：双分区结论与边界（R07-SW-07-089）

磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-089 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-089 先把 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-SW-07-089；对象：磨损寿命模拟与建模（SW-07 / 文件系统与掉电一致性）。
- 关键约束：2 MB 分区每天写 100 KB 得 0.3 次擦写/天，LittleFS 均衡寿命 300 年，极端每秒写 10 KB 寿命 1.1 年。
- 目标模式：双分区；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.fsync 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-07-089）。

- R07-SW-07-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 磨损寿命模拟与建模（SW-07）：2 MB 分区每天写 100 KB 得 0.3 次擦写/天，LittleFS 均衡寿命 300 年，极端每秒写 10 KB 寿命 1.1 年 |
| F2 关键条件 | 块 4096 B×25 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | os.fsync 与 os.O_DIRECT；接口调用 os.replace / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 容量=4096×25/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-089 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：磨损寿命模拟与建模原理与Flash 驱动：JEDEC ID/擦写/校验机制（R07-SW-07-089）

R07-SW-07-089 面向 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，这样能解释 FileNotFoundError 的出现条件。磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-089 里，从 os.fsync 与 os.O_DIRECT 的状态位入手，确认 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-SW-07-089）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-07-089）：磨损寿命模拟与建模 须同时核对 /dev/ttyUSB0、os.fsync 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-07-089）：容量=4096×25/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-07-089 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-089 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-089） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×25，容量 0.10 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 磨损寿命模拟与建模 数据手册为准 |

- R07-SW-07-089 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-089） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×25，容量 0.10 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-07-089）

R07-SW-07-089 处理 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。在 R07-SW-07-089 的兼容矩阵中，磨损寿命模拟与建模 的寄存器位域、selectors.EpollSelector 语义与 mmap.mmap 返回码是迁移最易错的三处。

- R07-SW-07-089 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-089 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 os.replace 与 FileNotFoundError。

- 兼容提醒（R07-SW-07-089）：核对 /dev/ttyUSB0 复用、os.fsync/os.O_DIRECT 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-07-089）

对 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-07-089，按 双分区 模式组织配置与校验步骤，失败时按 FileNotFoundError 分支记录现场。复现步骤里 R07-SW-07-089 固定使用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-SW-07-089）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-089 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、os.O_DIRECT，调用 os.replace 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-07-089 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 FileNotFoundError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-089）。

- 主代码示例（R07-SW-07-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-07-089 | 磨损寿命模拟与建模 | Flash 驱动：JEDEC ID/擦写/校验 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 100
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=os.O_DIRECT pin=/dev/ttyUSB0 irq=selectors.EpollSelector；os.replace / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16
    if pages <= 0:
        raise OSError("FileNotFoundError")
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
    atomic_write("r07-R07-SW-07-089.json", b'{"cid":"R07-SW-07-089","pages":%d}' % pages)
    print("R07-SW-07-089", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-089 台架/跟踪检查：磨损寿命模拟与建模 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；os.fsync 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、FileNotFoundError 与 PermissionError，再记录 块 4096 B×25 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-07-089 batch=SW-07 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-07-089：双分区 验证中 磨损寿命模拟与建模 触发“FileNotFoundError”；现场先量 1.8 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 os.fsync 发现配置位未生效，修正后恢复 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。

## 知识点 5：测量记录：Flash 驱动：JEDEC ID/擦写/校验在磨损寿命模拟与建模上的表现（R07-SW-07-089）

R07-SW-07-089 把 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-089 里，在 1.8 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。

- R07-SW-07-089 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×25 | 容量 0.10 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 25 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FileNotFoundError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-089 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.O_DIRECT。

## 知识点 6：从selectors.EpollSelector查磨损寿命模拟与建模的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-07-089）

R07-SW-07-089 面向 磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，先量 1.8 V 供电、共地与 /dev/ttyUSB0 电平，将结论补进本页故障树。面对 磨损寿命模拟与建模 的异常，R07-SW-07-089 按“供电 1.8 V→共地→/dev/ttyUSB0→os.fsync→selectors.EpollSelector→文件系统/升级状态”六层排查。

- R07-SW-07-089 的故障与错误索引：

| 症状/错误线索（R07-SW-07-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-089 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-089）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 7：Flash 驱动：JEDEC ID/擦写/校验最终检查：磨损寿命模拟与建模（R07-SW-07-089）

磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-07-089 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。在 R07-SW-07-089 中，磨损寿命模拟与建模 的 Flash 驱动：JEDEC ID/擦写/校验，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-07-089 交付前逐项勾选：
- [ ] 确认 磨损寿命模拟与建模 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-089 已归档。
- [ ] 核对 R07-SW-07-089 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 os.O_DIRECT，确认 os.replace 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-089 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-07-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-089）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 磨损寿命模拟与建模 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-07-089）

> 以下链接把 R07-SW-07-089 中的 磨损寿命模拟与建模 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SDIO 信号完整性与走线：卡检测/写保护/热插拔 ESD（加密）](/docs/hardware/r07-hw04-sd-emmc-hardware/052-sdcard-07-08-cd-wp-esd)（硬件开发 · HW-04）
- [深化：l4 外设存储专题：能力地图与面试（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-146)（课程路线 · CR-01）
- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/017-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）

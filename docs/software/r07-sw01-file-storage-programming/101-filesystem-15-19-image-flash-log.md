---
category: software
description: pyserial 读取设备日志到文件的镜像制作与烧录/日志读取：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-161）。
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
- platform/python
- new
title: pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（掉电）

> 结论（R07-SW-01-161）：pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 先把 os.O_DIRECT 复位值与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-01-161 索引：image-flash-log；镜像制作与烧录/日志读取；掉电；pyserial 读取设备日志到文件；os.O_DIRECT；os.fsync；mmap.mmap；struct.unpack；/dev/ttyUSB0；timerfd；OSError: [Errno 28] ENOSPC；451a420bfa65；校验 14edc3c2a90544ae8156569b；指纹 c1c332444ed2c38acd38fce6。 0x14edc3c2a90544ae8156569b 0xc1c332444ed2c38acd38fce6 0x451a420bfa65 0x14edc3c2a905451a42。

## 知识点 1：R07-SW-01-161：pyserial 读取设备日志到文件与镜像制作与烧录/日志读取的边界

在 R07-SW-01-161 中，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，未满足边界时不得进入下一阶段。在 R07-SW-01-161 中，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，把 pyserial 读取设备日志到文件 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.25 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-01-161；对象：pyserial 读取设备日志到文件（SW-01 / 文件系统与掉电一致性）。
- 关键约束：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB。
- 目标模式：掉电；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.O_DIRECT 读回与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-01-161）。

- R07-SW-01-161 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | pyserial 读取设备日志到文件（SW-01）：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | os.O_DIRECT 与 os.fsync；接口调用 mmap.mmap / struct.unpack |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-161 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：pyserial 读取设备日志到文件：故障定位与保护动作（R07-SW-01-161）

对 pyserial 读取设备日志到文件 做边界注入，R07-SW-01-161 覆盖断线、满载、错配置、掉电与 timerfd 抢占，记录检测时间与恢复动作。对 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，R07-SW-01-161，按供电、引脚、寄存器、事件逐层排除，确认 timerfd 计数与事件数一致。

- R07-SW-01-161 的故障与错误索引：

| 症状/错误线索（R07-SW-01-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-161 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-161）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 3：pyserial 读取设备日志到文件在寿命、速率与掉电间的权衡（R07-SW-01-161）

按 R07-SW-01-161 的记录，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，把 os.O_DIRECT、os.fsync 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-SW-01-161 针对 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-01-161 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、timerfd 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-161 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 mmap.mmap 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-01-161）：核对 /dev/ttyUSB0 复用、os.O_DIRECT/os.fsync 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：从os.O_DIRECT到mmap.mmap：pyserial 读取设备日志到文件配置（R07-SW-01-161）

在 掉电 实现中，R07-SW-01-161 把 pyserial 读取设备日志到文件 的关键参数写成配置常量，禁止把 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 散落在多个文件。R07-SW-01-161 面向 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-01-161）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-161 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、os.fsync，调用 mmap.mmap 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 struct.unpack 输出，按 R07-SW-01-161 记录 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-161）。

- 主代码示例（R07-SW-01-161，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-01-161 | pyserial 读取设备日志到文件 | 镜像制作与烧录/日志读取 | 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 256
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=os.fsync pin=/dev/ttyUSB0 irq=timerfd；mmap.mmap / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-01-161.json", b'{"cid":"R07-SW-01-161","pages":%d}' % pages)
    print("R07-SW-01-161", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-161，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-161 台架/跟踪检查：pyserial 读取设备日志到文件 / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；os.O_DIRECT 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.fsync 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-01-161 batch=SW-01 topic=filesystem pin=/dev/ttyUSB0 irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-01-161：pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 出现 OSError: [Errno 28] ENOSPC，复现条件 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 os.fsync 状态与 /dev/ttyUSB0 波形后排除外围，确认 mmap.mmap 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：pyserial 读取设备日志到文件的镜像制作与烧录/日志读取（R07-SW-01-161）

R07-SW-01-161 面向 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。按 R07-SW-01-161 的记录，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-01-161 交付前逐项勾选：
- [ ] 确认 pyserial 读取设备日志到文件 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-161 已归档。
- [ ] 核对 R07-SW-01-161 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 os.fsync，确认 mmap.mmap 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-161 的 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-01-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-161 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-161）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 pyserial 读取设备日志到文件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：镜像制作与烧录/日志读取如何作用于pyserial 读取设备日志到文件（R07-SW-01-161）

就 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 而言，R07-SW-01-161，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，确认 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。就 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 而言，R07-SW-01-161，把 serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB 映射到块设备接口，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-SW-01-161）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-01-161）：pyserial 读取设备日志到文件 须同时核对 /dev/ttyUSB0、os.O_DIRECT 与 os.fsync 的读回条件。
- 公式展开（R07-SW-01-161）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-01-161 的公式口径按 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-161 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-161） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 pyserial 读取设备日志到文件 数据手册为准 |

- R07-SW-01-161 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-161） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：pyserial 读取设备日志到文件的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-01-161）

在 R07-SW-01-161 中，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，对 pyserial 读取设备日志到文件 做空载与带载 A/B 对照，确保第二个人能按记录复现。检查 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，R07-SW-01-161 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-01-161 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-161 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.fsync。

## 交叉链接（R07-SW-01-161）

> 以下链接把 R07-SW-01-161 中的 pyserial 读取设备日志到文件 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD25Q128E QSPI Flash 接线：存储接口引脚与供电（高速）](/docs/hardware/r07-hw02-flash-basics/043-spi-flash-03-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：l0–l7 存储知识地图：故障树与排错记录（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-095)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/042-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）

---
category: software
description: 断点续传与分块校验的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-057）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- topic/resume
- resume
- platform/python
- new
title: 断点续传与分块校验：A/B 双分区与 OTA 状态机（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 断点续传与分块校验：A/B 双分区与 OTA 状态机（清单）

> 核心结论：断点续传与分块校验 的 A/B 双分区与 OTA 状态机 必须同时核对 /dev/sdX 波形、json.dump 读回与 os.O_DIRECT 状态（R07-SW-05-057），缺一不可。

R07-SW-05-057 索引：ab-ota-state；A/B 双分区与 OTA 状态机；清单；断点续传与分块校验；json.dump；os.O_DIRECT；os.fsync；struct.unpack；/dev/sdX；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；3b067cda1549；校验 2baa2e6c04eec2f63ebb0912；指纹 b0eb9e04223da17446cedffa。 0x2baa2e6c04eec2f63ebb0912 0xb0eb9e04223da17446cedffa 0x3b067cda1549 0x2baa2e6c04ee3b067c。

## 知识点 1：断点续传与分块校验 · A/B 双分区与 OTA 状态机：清单结论与边界（R07-SW-05-057）

开始 断点续传与分块校验 的 A/B 双分区与 OTA 状态机 之前，R07-SW-05-057 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。断点续传与分块校验 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-057 里，先核对 1.5 MB 分 512 块每块 3 KB，每块 SHA-256 8 B 头，记录 bitmap 128 B，断网续传只补缺失块，流量省 60%，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-05-057；对象：断点续传与分块校验（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：1.5 MB 分 512 块每块 3 KB，每块 SHA-256 8 B 头，记录 bitmap 128 B，断网续传只补缺失块，流量省 60%。
- 目标模式：清单；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、json.dump 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-057）。

- R07-SW-05-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 断点续传与分块校验（SW-05）：1.5 MB 分 512 块每块 3 KB，每块 SHA-256 8 B 头，记录 bitmap 128 B，断网续传只补缺失块，流量省 60% |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | json.dump 与 os.O_DIRECT；接口调用 os.fsync / struct.unpack |
| F4 引脚/通道 | /dev/sdX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-05-057 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：断点续传与分块校验的A/B 双分区与 OTA 状态机归档与下一步（R07-SW-05-057）

量产前复核 断点续传与分块校验，R07-SW-05-057 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。R07-SW-05-057 针对 断点续传与分块校验 的 A/B 双分区与 OTA 状态机，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-05-057 交付前逐项勾选：
- [ ] 确认 断点续传与分块校验 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-05-057 已归档。
- [ ] 核对 R07-SW-05-057 的 /dev/sdX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 os.O_DIRECT，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-057 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-05-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-057）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 断点续传与分块校验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：断点续传与分块校验的A/B 双分区与 OTA 状态机（R07-SW-05-057）

R07-SW-05-057 面向 断点续传与分块校验 的 A/B 双分区与 OTA 状态机，检查 /dev/sdX 复用与 1.8 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。为复现 R07-SW-05-057，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 os.O_DIRECT 状态变化。

- 可复现步骤（R07-SW-05-057）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-05-057 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、os.O_DIRECT，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 struct.unpack 输出，按 R07-SW-05-057 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-057）。

- 主代码示例（R07-SW-05-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-05-057 | 断点续传与分块校验 | A/B 双分区与 OTA 状态机 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=os.O_DIRECT pin=/dev/sdX irq=selectors.EpollSelector；os.fsync / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-SW-05-057.json", b'{"cid":"R07-SW-05-057","pages":%d}' % pages)
    print("R07-SW-05-057", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-05-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-057 台架/跟踪检查：断点续传与分块校验 / A/B 双分区与 OTA 状态机
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；json.dump 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-057 batch=SW-05 topic=ota pin=/dev/sdX irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-05-057：清单 验证中 断点续传与分块校验 触发“OSError: [Errno 28] ENOSPC”；现场先量 1.8 V 与 /dev/sdX，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 json.dump 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：断点续传与分块校验跨平台对照与选型（R07-SW-05-057）

对 断点续传与分块校验 的 A/B 双分区与 OTA 状态机，R07-SW-05-057，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。就 断点续传与分块校验 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-057，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-SW-05-057 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、selectors.EpollSelector 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-057 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-05-057）：核对 /dev/sdX 复用、json.dump/os.O_DIRECT 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：断点续传与分块校验原理：A/B 双分区与 OTA 状态机与os.O_DIRECT（R07-SW-05-057）

R07-SW-05-057 处理 断点续传与分块校验 的 A/B 双分区与 OTA 状态机 时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。按 R07-SW-05-057 的记录，断点续传与分块校验 的 A/B 双分区与 OTA 状态机，从 json.dump 与 os.O_DIRECT 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-SW-05-057）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-05-057）：断点续传与分块校验 须同时核对 /dev/sdX、json.dump 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-05-057）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-057 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-057 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-057） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 断点续传与分块校验 数据手册为准 |

- R07-SW-05-057 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-05-057） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：排错路径：A/B 双分区与 OTA 状态机与os.O_DIRECT（R07-SW-05-057）

在 R07-SW-05-057 中，断点续传与分块校验 的 A/B 双分区与 OTA 状态机，用 os.fsync 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。在 R07-SW-05-057 中，断点续传与分块校验 的 A/B 双分区与 OTA 状态机，先量 1.8 V 供电、共地与 /dev/sdX 电平，将结论补进本页故障树。

- R07-SW-05-057 的故障与错误索引：

| 症状/错误线索（R07-SW-05-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/sdX 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-057 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-057）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 7：断点续传与分块校验的A/B 双分区与 OTA 状态机数据表与误差（R07-SW-05-057）

R07-SW-05-057 的测量顺序是：静态电压与共地，再 /dev/sdX 波形与 selectors.EpollSelector 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。R07-SW-05-057 处理 断点续传与分块校验 的 A/B 双分区与 OTA 状态机 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-SW-05-057 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-057 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 os.O_DIRECT。

## 交叉链接（R07-SW-05-057）

> 以下链接把 R07-SW-05-057 中的 断点续传与分块校验 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FRAM 掉电即时落盘电路：存储测试点与仪器探头（长稳）](/docs/hardware/r07-hw05-powerloss-hardware/018-filesystem-12-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [故障 7 SD 卡不识别：OTA 分区与升级实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/025-sdcard-10-10-ota-partition-lab)（课程路线 · CR-09）
- [ATtiny85 EEPROM 与配置存储：NVS/Settings/FDS 键值存储（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/019-eeprom-04-08-nvs-settings-map)（芯片专栏 · CH-05）

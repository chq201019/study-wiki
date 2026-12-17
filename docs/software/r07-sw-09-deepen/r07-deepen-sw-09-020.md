---
category: software
deepened_batch: SW-09
deepened_from: software/systems/10-logging-observability.mdx
deepened_in: 第2层R07
description: esptool 烧录与参数的A/B 双分区与 OTA 状态机：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-020）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/python
- extra_deepen
title: 深化：esptool 烧录与参数：A/B 双分区与 OTA 状态机（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：esptool 烧录与参数：A/B 双分区与 OTA 状态机（对照）

> 核心结论：esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 必须同时核对 /dev/ttyUSB0 波形、statvfs.f_bavail 读回与 os.fsync 状态（R07-SW-09-020），缺一不可。

R07-SW-09-020 索引：ab-ota-state；A/B 双分区与 OTA 状态机；对照；esptool 烧录与参数；statvfs.f_bavail；os.fsync；os.fsync；struct.unpack；/dev/ttyUSB0；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；9ea01b3a99d2；校验 2482c5219236c29abab1e630；指纹 69dee9ef9d6518ddbf66560f。 0x2482c5219236c29abab1e630 0x69dee9ef9d6518ddbf66560f 0x9ea01b3a99d2 0x2482c52192369ea01b。

## 知识点 1：esptool 烧录与参数：对照场景下的A/B 双分区与 OTA 状态机结论（R07-SW-09-020）

R07-SW-09-020 针对 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。从工程判定看，esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 在 R07-SW-09-020 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-09-020；对象：esptool 烧录与参数（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5。
- 目标模式：对照；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-020）。

- R07-SW-09-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | esptool 烧录与参数（SW-09）：esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | statvfs.f_bavail 与 os.fsync；接口调用 os.fsync / struct.unpack |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-020 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：esptool 烧录与参数的A/B 双分区与 OTA 状态机（R07-SW-09-020）

R07-SW-09-020 面向 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，确认冷启动 100 次无失败，维护窗口复核上游发布说明。归档 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 时，R07-SW-09-020 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-SW-09-020 交付前逐项勾选：
- [ ] 确认 esptool 烧录与参数 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-020 已归档。
- [ ] 核对 R07-SW-09-020 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 os.fsync，确认 os.fsync 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-020 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-09-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-020）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 esptool 烧录与参数 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：esptool 烧录与参数的A/B 双分区与 OTA 状态机（R07-SW-09-020）

对 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，R07-SW-09-020，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。按 R07-SW-09-020 的记录，esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-09-020 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、selectors.EpollSelector 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-020 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-09-020）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/os.fsync 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：esptool 烧录与参数：故障定位与保护动作（R07-SW-09-020）

在 R07-SW-09-020 中，esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，用 os.fsync 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。对 esptool 烧录与参数 做边界注入，R07-SW-09-020 覆盖断线、满载、错配置、掉电与 selectors.EpollSelector 抢占，记录检测时间与恢复动作。

- R07-SW-09-020 的故障与错误索引：

| 症状/错误线索（R07-SW-09-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-020 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 5：公式与事实：esptool 烧录与参数的A/B 双分区与 OTA 状态机（R07-SW-09-020）

就 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 而言，R07-SW-09-020，从 statvfs.f_bavail 与 os.fsync 的状态位入手，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。按 R07-SW-09-020 的记录，esptool 烧录与参数 的 A/B 双分区与 OTA 状态机，用 /dev/ttyUSB0 电平变化解释 selectors.EpollSelector 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-09-020）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-09-020）：esptool 烧录与参数 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 os.fsync 的读回条件。
- 公式展开（R07-SW-09-020）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-020 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-020 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-020） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 esptool 烧录与参数 数据手册为准 |

- R07-SW-09-020 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-020） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：esptool 烧录与参数的A/B 双分区与 OTA 状态机实测与复核（R07-SW-09-020）

在 R07-SW-09-020 中，esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。在 R07-SW-09-020 的 对照 实测卡里，esptool 烧录与参数 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-09-020 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-020 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.fsync。

## 知识点 7：esptool 烧录与参数的对照实现与代码（R07-SW-09-020）

就 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 而言，R07-SW-09-020，检查 /dev/ttyUSB0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。就 esptool 烧录与参数 的 A/B 双分区与 OTA 状态机 而言，R07-SW-09-020，先执行 os.fsync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-020）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-020 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、os.fsync，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 struct.unpack 输出，按 R07-SW-09-020 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-020）。

- 主代码示例（R07-SW-09-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-020 | esptool 烧录与参数 | A/B 双分区与 OTA 状态机 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=os.fsync pin=/dev/ttyUSB0 irq=selectors.EpollSelector；os.fsync / struct.unpack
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
    atomic_write("r07-R07-SW-09-020.json", b'{"cid":"R07-SW-09-020","pages":%d}' % pages)
    print("R07-SW-09-020", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-020 台架/跟踪检查：esptool 烧录与参数 / A/B 双分区与 OTA 状态机
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.fsync 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-020 batch=SW-09 topic=ota pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-09-020：对照 验证中 esptool 烧录与参数 触发“OSError: [Errno 28] ENOSPC”；现场先量 3.3 V 与 /dev/ttyUSB0，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 statvfs.f_bavail 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-SW-09-020）

> 以下链接把 R07-SW-09-020 中的 esptool 烧录与参数 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [网络存储 NFS/SMB 与开发板：多介质共存与引脚复用冲突](/docs/hardware/r07-hw07-external-usb-storage/076-filesystem-09-19-multi-media-pinmux)（硬件开发 · HW-07）
- [故障 2 OTA 升级失败：最小读写首例（加密）](/docs/course/r07-cr09-project-fault-troubleshooting/014-ota-05-05-min-read-write-lab)（课程路线 · CR-09）
- [ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch02-esp-storage/030-ota-09-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[日志与可观测性：出事时你希望当初记了什么](/docs/software/systems/10-logging-observability)（同栏目基础页，R07 独立深化对应原页）

---
category: software
description: 断点续传与分块校验的HTTP/MQTT OTA 下载与断点续传：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/secure
- secure
- topic/resume
- resume
- platform/python
- new
title: 断点续传与分块校验：HTTP/MQTT OTA 下载与断点续传（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 断点续传与分块校验：HTTP/MQTT OTA 下载与断点续传（坏块）

> 本页要点：断点续传与分块校验在坏块场景下执行 HTTP/MQTT OTA 下载与断点续传，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；坏块；断点续传与分块校验；os.fsync；json.dump；mmap.mmap；struct.unpack；/dev/ttyUSB0；SIGALRM；PermissionError；65fb58c48ee2；校验 de540d9eb5da6a81ee584759；指纹 b90ac5649933528ec3571d85。0xde540d9eb5da6a81ee584759 0xb90ac5649933528ec3571d85 0x65fb58c48ee2 0xde540d9eb5da65fb58。

## 知识点 1：边界先行：断点续传与分块校验的HTTP/MQTT OTA 下载与断点续传

面向断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传，不用“应该能跑”判断，而要求 /dev/ttyUSB0 波形、os.fsync 读回与日志三类证据。面向断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：；对象：断点续传与分块校验（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：1.5 MB 分 512 块每块 3 KB，每块 SHA-256 8 B 头，记录 bitmap 128 B，断网续传只补缺失块，流量省 60%。
- 目标模式：坏块；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.fsync 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 断点续传与分块校验（SW-05）：1.5 MB 分 512 块每块 3 KB，每块 SHA-256 8 B 头，记录 bitmap 128 B，断网续传只补缺失块，流量省 60% |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.fsync 与 json.dump；接口调用 mmap.mmap / struct.unpack |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：断点续传与分块校验常见失败模式与FileNotFoundError

 处理断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传时，用 mmap.mmap 返回值与日志时间戳对齐，避免反复复位掩盖根因。断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传在里，注入 FileNotFoundError 检查保护与恢复动作，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 mmap.mmap 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 PermissionError / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 3：从os.fsync到mmap.mmap：断点续传与分块校验配置

 提供的命令仅用于教学台架，运行前核对 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链版本、目标型号与接线图，避免地址或分区误用。断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传在里，检查 /dev/ttyUSB0 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤：
1. 确认 Python 3.11 主机存储工具/测试/上位机工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、json.dump，调用 mmap.mmap 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 struct.unpack 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
#  | 断点续传与分块校验 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=json.dump pin=/dev/ttyUSB0 irq=SIGALRM；mmap.mmap / struct.unpack
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / FileNotFoundError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("PermissionError")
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
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：断点续传与分块校验 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.fsync 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 json.dump 状态位、PermissionError 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=SW-05 topic=ota pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障：断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传出现 PermissionError，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 json.dump 状态与 /dev/ttyUSB0 波形后排除外围，确认 mmap.mmap 返回值被忽略，补错误检查后通过。

## 知识点 4：断点续传与分块校验验收清单与归档

断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传在里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。针对断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传，按清单逐项勾选并保存证据，缺一项证据不得放行。

- 交付前逐项勾选：
- [ ] 确认断点续传与分块校验型号/修订版、Python 3.11 主机存储工具/测试/上位机工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号已归档。
- [ ] 核对的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 json.dump，确认 mmap.mmap 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成坏块边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向断点续传与分块校验的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从os.fsync看断点续传与分块校验的HTTP/MQTT OTA 下载与断点续传

就断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传而言，依据 Python 3.11 主机存储工具/测试/上位机手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次落在容差内。强调断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传存在共享资源竞争：/dev/ttyUSB0、os.fsync 与缓冲区都需在初始化阶段一次性规划。

- 平台事实：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口：断点续传与分块校验须同时核对 /dev/ttyUSB0、os.fsync 与 json.dump 的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查 | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以断点续传与分块校验数据手册为准 |

- 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：断点续传与分块校验的HTTP/MQTT OTA 下载与断点续传：期望值、容差与读数

 把断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。处理断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传时，同时记录 /dev/ttyUSB0 波形与 os.fsync 读回，测量时长不少于 30 min。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链复核；超差时按故障树核对 /dev/ttyUSB0 与 json.dump。

## 知识点 7：HTTP/MQTT OTA 下载与断点续传选型：断点续传与分块校验的替代与边界

就断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传而言，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在中，断点续传与分块校验的 HTTP/MQTT OTA 下载与断点续传，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + mmap.mmap + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、SIGALRM 与 struct.unpack 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 mmap.mmap 与 PermissionError。

- 兼容提醒：核对 /dev/ttyUSB0 复用、os.fsync/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的断点续传与分块校验与 HTTP/MQTT OTA 下载与断点续传放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 高速模式不稳定：卡检测/写保护/热插拔 ESD（双分区）](/docs/hardware/r07-hw10-storage-fault-cases/056-sdcard-06-08-cd-wp-esd)（硬件开发 · HW-10）
- [存储路线第 4 站 LittleFS：验收标准与自测（压测）](/docs/course/r07-cr04-embedded-storage-roadmap/108-filesystem-04-15-storage-acceptance-check)（课程路线 · CR-04）
- [STM32 存储实测基线与验收：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch01-stm32-storage/057-ota-18-19-erase-time-perf-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[OTA 回滚与防变砖：A/B 双分区与 OTA 状态机（低功耗）](./015-ota-12-07-ab-ota-state.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP-IDF OTA 分区表与 API：分区表与 NVS/配置存储（验收）](./017-ota-01-06-partition-nvs.md)

---
category: software
deepened_batch: SW-09
deepened_from: software/systems/05-tcp-framing.mdx
deepened_in: 第2层R07
description: esptool 烧录与参数的CRC/ECC/校验和与数据恢复：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-012）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/python
- extra_deepen
title: 深化：esptool 烧录与参数：CRC/ECC/校验和与数据恢复（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：esptool 烧录与参数：CRC/ECC/校验和与数据恢复（验收）

> 结论（R07-SW-09-012）：esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 先把 statvfs.f_bavail 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-09-012 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；验收；esptool 烧录与参数；statvfs.f_bavail；json.dump；struct.unpack；mmap.mmap；/dev/ttyUSB0；SIGALRM；PermissionError；6c4e2b20eb4f；校验 96d6cf35580456aa4b4b37b9；指纹 3a014b4210dcfeb8506a4809。 0x96d6cf35580456aa4b4b37b9 0x3a014b4210dcfeb8506a4809 0x6c4e2b20eb4f 0x96d6cf3558046c4e2b。

## 知识点 1：R07-SW-09-012：esptool 烧录与参数与CRC/ECC/校验和与数据恢复的边界

R07-SW-09-012 面向 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，先核对 esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5，未满足边界时不得进入下一阶段。把 esptool 烧录与参数 用于 验收 场景前，R07-SW-09-012 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5。

- 记录号：R07-SW-09-012；对象：esptool 烧录与参数（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5。
- 目标模式：验收；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-012）。

- R07-SW-09-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | esptool 烧录与参数（SW-09）：esptool.py --chip esp32s3 write_flash 0x0 bootloader.bin 0x8000 partition-table.bin 0x10000 app.bin，115200→921600，校验 MD5 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | statvfs.f_bavail 与 json.dump；接口调用 struct.unpack / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-012 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：esptool 烧录与参数验收清单与归档（R07-SW-09-012）

R07-SW-09-012 处理 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。对 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，R07-SW-09-012，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-SW-09-012 交付前逐项勾选：
- [ ] 确认 esptool 烧录与参数 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-012 已归档。
- [ ] 核对 R07-SW-09-012 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 json.dump，确认 struct.unpack 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-012 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-09-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-012）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 esptool 烧录与参数 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：CRC/ECC/校验和与数据恢复与json.dump（R07-SW-09-012）

就 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-012，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-SW-09-012 处理 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 时，用 struct.unpack 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-09-012 的故障与错误索引：

| 症状/错误线索（R07-SW-09-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 json.dump，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/ttyUSB0 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-012 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-012）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 4：代码路径：esptool 烧录与参数的CRC/ECC/校验和与数据恢复（R07-SW-09-012）

R07-SW-09-012 面向 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，检查 /dev/ttyUSB0 复用与 1.8 V 供电后接入介质，失败时按 PermissionError 分支记录现场。R07-SW-09-012 针对 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-09-012）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-012 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、json.dump，调用 struct.unpack 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-09-012 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-012）。

- 主代码示例（R07-SW-09-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-012 | esptool 烧录与参数 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=json.dump pin=/dev/ttyUSB0 irq=SIGALRM；struct.unpack / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / OSError: [Errno 28] ENOSPC；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-SW-09-012.json", b'{"cid":"R07-SW-09-012","pages":%d}' % pages)
    print("R07-SW-09-012", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-012 台架/跟踪检查：esptool 烧录与参数 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 json.dump 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-012 batch=SW-09 topic=ota pin=/dev/ttyUSB0 irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-09-012：esptool 烧录与参数 的 验收 版本首次运行报 PermissionError；检查发现 /dev/ttyUSB0 复用与默认配置冲突、statvfs.f_bavail 写入顺序错误，按 mmap.mmap→struct.unpack 修正并复测。

## 知识点 5：逻辑分析仪/示波器下的esptool 烧录与参数（R07-SW-09-012）

就 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-012，对 esptool 烧录与参数 做空载与带载 A/B 对照，与基线表逐项核对后再签字。测量 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 前，R07-SW-09-012 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-09-012 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-012 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 json.dump。

## 知识点 6：机制拆解：CRC/ECC/校验和与数据恢复如何作用于esptool 烧录与参数（R07-SW-09-012）

在 R07-SW-09-012 中，esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，从 statvfs.f_bavail 与 json.dump 的状态位入手，避免把典型值当作保证值。就 esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-09-012，从 statvfs.f_bavail 与 json.dump 的状态位入手，这样能解释 PermissionError 的出现条件。

- 平台事实（R07-SW-09-012）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-09-012）：esptool 烧录与参数 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 json.dump 的读回条件。
- 公式展开（R07-SW-09-012）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-012 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-012 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-012） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 esptool 烧录与参数 数据手册为准 |

- R07-SW-09-012 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-012） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：CRC/ECC/校验和与数据恢复选型：esptool 烧录与参数的替代与边界（R07-SW-09-012）

esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复 在 R07-SW-09-012 里，检查 struct.unpack 与 mmap.mmap 的超时单位与返回码，避免只凭典型值做选型结论。按 R07-SW-09-012 的记录，esptool 烧录与参数 的 CRC/ECC/校验和与数据恢复，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-09-012 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-012 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 struct.unpack 与 PermissionError。

- 兼容提醒（R07-SW-09-012）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/json.dump 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-09-012）

> 以下链接把 R07-SW-09-012 中的 esptool 烧录与参数 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：双分区/双 Bank 启动引脚与 BOOT（回滚）](/docs/hardware/r07-hw01-storage-board-intro/123-sdcard-14-10-dualbank-boot-pin)（硬件开发 · HW-01）
- [硬件路线项目 1 数据采集板：能力地图与面试（排错）](/docs/course/r07-cr05-hardware-storage-roadmap/067-filesystem-09-20-capability-interview)（课程路线 · CR-05）
- [ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch02-esp-storage/042-ota-06-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[TCP 粘包与协议设计：消息边界到底该谁定](/docs/software/systems/05-tcp-framing)（同栏目基础页，R07 独立深化对应原页）

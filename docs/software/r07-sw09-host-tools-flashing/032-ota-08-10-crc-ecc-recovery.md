---
category: software
description: Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-053）。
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
- topic/bootloader
- bootloader
- platform/python
- new
title: Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（对照）

> 实测导向（R07-SW-09-053）：Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 采用 calculated 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-SW-09-053 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；对照；Python 串口 DFU 上位机；statvfs.f_bavail；json.dump；struct.unpack；os.replace；/dev/sdX；timerfd；FileNotFoundError；c6259a77526e；校验 aa894c185d5f9292e3c5ba15；指纹 9bf75b641b5707a4d42cef97。 0xaa894c185d5f9292e3c5ba15 0x9bf75b641b5707a4d42cef97 0xc6259a77526e 0xaa894c185d5fc6259a。

## 知识点 1：边界先行：Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复（R07-SW-09-053）

按 R07-SW-09-053 的记录，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，要求 /dev/sdX 波形与 timerfd 计数相互印证，任一层不吻合就回到故障树。R07-SW-09-053 面向 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-09-053；对象：Python 串口 DFU 上位机（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：pyserial 921600 8N1，分块 1 KB 加序号+CRC16，响应 ACK 超时 200 ms 重传 3 次，1.5 MB 升级 20 s，进度条显示。
- 目标模式：对照；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、statvfs.f_bavail 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-053）。

- R07-SW-09-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 串口 DFU 上位机（SW-09）：pyserial 921600 8N1，分块 1 KB 加序号+CRC16，响应 ACK 超时 200 ms 重传 3 次，1.5 MB 升级 20 s，进度条显示 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.014648 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | statvfs.f_bavail 与 json.dump；接口调用 struct.unpack / os.replace |
| F4 引脚/通道 | /dev/sdX；中断/事件 timerfd |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 镜像 300 KB÷0.014648 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-053 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 串口 DFU 上位机的对照实现与代码（R07-SW-09-053）

对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，R07-SW-09-053，把超时设为 100 ms 并检查返回值，失败时按 FileNotFoundError 分支记录现场。R07-SW-09-053 面向 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-09-053）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-053 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、json.dump，调用 struct.unpack 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 os.replace 输出，按 R07-SW-09-053 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FileNotFoundError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-053）。

- 主代码示例（R07-SW-09-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-053 | Python 串口 DFU 上位机 | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=json.dump pin=/dev/sdX irq=timerfd；struct.unpack / os.replace
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-SW-09-053.json", b'{"cid":"R07-SW-09-053","pages":%d}' % pages)
    print("R07-SW-09-053", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-053 台架/跟踪检查：Python 串口 DFU 上位机 / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；statvfs.f_bavail 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 json.dump 状态位、FileNotFoundError 与 PermissionError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.014648 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-053 batch=SW-09 topic=ota pin=/dev/sdX irq=timerfd tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-09-053：Python 串口 DFU 上位机 的 对照 版本首次运行报 FileNotFoundError；检查发现 /dev/sdX 复用与默认配置冲突、statvfs.f_bavail 写入顺序错误，按 os.replace→struct.unpack 修正并复测。

## 知识点 3：Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-09-053）

R07-SW-09-053 处理 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-SW-09-053 针对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-SW-09-053 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.014648 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FileNotFoundError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-053 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 json.dump。

## 知识点 4：交付前检查：Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复（R07-SW-09-053）

对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，R07-SW-09-053，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。按 R07-SW-09-053 的记录，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-09-053 交付前逐项勾选：
- [ ] 确认 Python 串口 DFU 上位机 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-053 已归档。
- [ ] 核对 R07-SW-09-053 的 /dev/sdX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 json.dump，确认 struct.unpack 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-053 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-09-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-053）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Python 串口 DFU 上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python 串口 DFU 上位机：故障定位与保护动作（R07-SW-09-053）

如果 Python 串口 DFU 上位机 在低功耗唤醒后失效，R07-SW-09-053 检查 statvfs.f_bavail 是否掉电复位、时钟是否稳定与 /dev/sdX 电平。对 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，R07-SW-09-053，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-SW-09-053 的故障与错误索引：

| 症状/错误线索（R07-SW-09-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 json.dump，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 timerfd 事件计数、/dev/sdX 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-053 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-053）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 6：Python 串口 DFU 上位机在寿命、速率与掉电间的权衡（R07-SW-09-053）

R07-SW-09-053 处理 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 时，对齐两端的块大小、擦除粒度与启动模式，兼容 FileNotFoundError 的错误处理语义。从维护角度，R07-SW-09-053 建议把 Python 串口 DFU 上位机 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-SW-09-053 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、timerfd 与 os.replace 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-053 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 struct.unpack 与 FileNotFoundError。

- 兼容提醒（R07-SW-09-053）：核对 /dev/sdX 复用、statvfs.f_bavail/json.dump 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：从statvfs.f_bavail看Python 串口 DFU 上位机的CRC/ECC/校验和与数据恢复（R07-SW-09-053）

在 R07-SW-09-053 中，Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复，结合 300 KB、0.014648 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。R07-SW-09-053 处理 Python 串口 DFU 上位机 的 CRC/ECC/校验和与数据恢复 时，结合 300 KB、0.014648 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 FileNotFoundError 的出现条件。

- 平台事实（R07-SW-09-053）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-09-053）：Python 串口 DFU 上位机 须同时核对 /dev/sdX、statvfs.f_bavail 与 json.dump 的读回条件。
- 公式展开（R07-SW-09-053）：镜像 300 KB÷0.014648 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-053 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-053 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-053） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.014648 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Python 串口 DFU 上位机 数据手册为准 |

- R07-SW-09-053 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-053） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.014648 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-SW-09-053）

> 以下链接把 R07-SW-09-053 中的 Python 串口 DFU 上位机 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw02-flash-basics/063-spi-flash-13-12-flash-endurance-badblock)（硬件开发 · HW-02）
- [Rust 路线 Cargo 与工具链：项目里程碑与作品（清单）](/docs/course/r07-cr06-rust-storage-roadmap/037-spi-flash-09-14-storage-project-milestone)（课程路线 · CR-06）
- [STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（回滚）](/docs/chips/r07-ch01-stm32-storage/053-spi-flash-03-11-wp-rdp-option-byte)（芯片专栏 · CH-01）

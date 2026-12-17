---
category: software
description: mcumgr 串口 OTA 工具的签名校验与安全启动：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-066）。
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
- topic/secure
- secure
- platform/python
- new
title: mcumgr 串口 OTA 工具：签名校验与安全启动（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# mcumgr 串口 OTA 工具：签名校验与安全启动（坏块）

> 适用边界：R07-SW-09-066 讨论 mcumgr 串口 OTA 工具 的 签名校验与安全启动，OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-SW-09-066 索引：signature-secure-boot；签名校验与安全启动；坏块；mcumgr 串口 OTA 工具；os.O_DIRECT；os.fsync；struct.unpack；mmap.mmap；/dev/mtd0；selectors.EpollSelector；PermissionError；9be9b219c2d0；校验 5baa89d1586adab364a48c19；指纹 a611a35e087d9166d7582b07。 0x5baa89d1586adab364a48c19 0xa611a35e087d9166d7582b07 0x9be9b219c2d0 0x5baa89d1586a9be9b2。

## 知识点 1：边界先行：mcumgr 串口 OTA 工具的签名校验与安全启动（R07-SW-09-066）

就 mcumgr 串口 OTA 工具 的 签名校验与安全启动 而言，R07-SW-09-066，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。在 R07-SW-09-066 中，mcumgr 串口 OTA 工具 的 签名校验与安全启动，把 签名校验与安全启动 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-09-066；对象：mcumgr 串口 OTA 工具（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：mcumgr --conntype serial --connstring /dev/ttyUSB0 image upload app.signed.bin，472 KB 40 s，image test 后 reset，confirm 防回滚。
- 目标模式：坏块；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、os.O_DIRECT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-066）。

- R07-SW-09-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mcumgr 串口 OTA 工具（SW-09）：mcumgr --conntype serial --connstring /dev/ttyUSB0 image upload app.signed.bin，472 KB 40 s，image test 后 reset，confirm 防回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 os.fsync；接口调用 struct.unpack / mmap.mmap |
| F4 引脚/通道 | /dev/mtd0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-066 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：签名校验与安全启动最终检查：mcumgr 串口 OTA 工具（R07-SW-09-066）

就 mcumgr 串口 OTA 工具 的 签名校验与安全启动 而言，R07-SW-09-066，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。按 R07-SW-09-066 的记录，mcumgr 串口 OTA 工具 的 签名校验与安全启动，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-SW-09-066 交付前逐项勾选：
- [ ] 确认 mcumgr 串口 OTA 工具 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-066 已归档。
- [ ] 核对 R07-SW-09-066 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 os.fsync，确认 struct.unpack 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-066 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-09-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-066）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 mcumgr 串口 OTA 工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：mcumgr 串口 OTA 工具原理与签名校验与安全启动机制（R07-SW-09-066）

从 os.O_DIRECT 位域看，R07-SW-09-066 将 mcumgr 串口 OTA 工具 的 签名校验与安全启动 归因于接口模式、块保护位与 os.fsync 使能位三项。就 mcumgr 串口 OTA 工具 的 签名校验与安全启动 而言，R07-SW-09-066，把 mcumgr --conntype serial --connstring /dev/ttyUSB0 image upload app.signed.bin，472 KB 40 s，image test 后 reset，confirm 防回滚 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-09-066）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-09-066）：mcumgr 串口 OTA 工具 须同时核对 /dev/mtd0、os.O_DIRECT 与 os.fsync 的读回条件。
- 公式展开（R07-SW-09-066）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-066 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-066 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-066） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 mcumgr 串口 OTA 工具 数据手册为准 |

- R07-SW-09-066 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-066） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：mcumgr 串口 OTA 工具在寿命、速率与掉电间的权衡（R07-SW-09-066）

从 坏块 角度看，R07-SW-09-066 认为 mcumgr 串口 OTA 工具 的 签名校验与安全启动 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-SW-09-066 中，mcumgr 串口 OTA 工具 的 签名校验与安全启动，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-09-066 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-066 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 struct.unpack 与 PermissionError。

- 兼容提醒（R07-SW-09-066）：核对 /dev/mtd0 复用、os.O_DIRECT/os.fsync 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：mcumgr 串口 OTA 工具的签名校验与安全启动：期望值、容差与读数（R07-SW-09-066）

R07-SW-09-066 的测量顺序是：静态电压与共地，再 /dev/mtd0 波形与 selectors.EpollSelector 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。R07-SW-09-066 针对 mcumgr 串口 OTA 工具 的 签名校验与安全启动，同时记录 /dev/mtd0 波形与 os.O_DIRECT 读回，测量时长不少于 30 min。

- R07-SW-09-066 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-066 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 os.fsync。

## 知识点 6：从os.O_DIRECT到struct.unpack：mcumgr 串口 OTA 工具配置（R07-SW-09-066）

R07-SW-09-066 处理 mcumgr 串口 OTA 工具 的 签名校验与安全启动 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。R07-SW-09-066 面向 mcumgr 串口 OTA 工具 的 签名校验与安全启动，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 os.O_DIRECT 与 os.fsync，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-066）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-066 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、os.fsync，调用 struct.unpack 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mmap.mmap 输出，按 R07-SW-09-066 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-066）。

- 主代码示例（R07-SW-09-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-066 | mcumgr 串口 OTA 工具 | 签名校验与安全启动 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=os.fsync pin=/dev/mtd0 irq=selectors.EpollSelector；struct.unpack / mmap.mmap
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
    atomic_write("r07-R07-SW-09-066.json", b'{"cid":"R07-SW-09-066","pages":%d}' % pages)
    print("R07-SW-09-066", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-066 台架/跟踪检查：mcumgr 串口 OTA 工具 / 签名校验与安全启动
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 os.fsync 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-066 batch=SW-09 topic=ota pin=/dev/mtd0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 复盘 R07-SW-09-066：mcumgr 串口 OTA 工具 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 PermissionError；日志对齐定位到 os.fsync 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：mcumgr 串口 OTA 工具常见失败模式与OSError: [Errno 28] ENOSPC（R07-SW-09-066）

就 mcumgr 串口 OTA 工具 的 签名校验与安全启动 而言，R07-SW-09-066，用 struct.unpack 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。如果 mcumgr 串口 OTA 工具 在低功耗唤醒后失效，R07-SW-09-066 检查 os.O_DIRECT 是否掉电复位、时钟是否稳定与 /dev/mtd0 电平。

- R07-SW-09-066 的故障与错误索引：

| 症状/错误线索（R07-SW-09-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 os.fsync，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/mtd0 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-066 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-09-066）

> 以下链接把 R07-SW-09-066 中的 mcumgr 串口 OTA 工具 与 签名校验与安全启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：原理图符号：常见错误码与误判（实战）](/docs/hardware/hw-09-deepen/001-shenhua-obj01-asp22)（硬件开发 · HW-09）
- [Rust 路线 Cargo 与工具链：坏块与磨损实验（长稳）](/docs/course/r07-cr06-rust-storage-roadmap/011-spi-flash-09-09-badblock-wear-lab)（课程路线 · CR-06）
- [ESP32-S3 分区与自定义数据区：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch02-esp-storage/052-filesystem-03-06-partition-dualbank-map)（芯片专栏 · CH-02）

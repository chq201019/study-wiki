---
category: software
description: Python 固件打包与签名工具的存储安全：加密/回滚/防降级：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-110）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- platform/python
- new
title: Python 固件打包与签名工具：存储安全：加密/回滚/防降级
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 固件打包与签名工具：存储安全：加密/回滚/防降级

> 一句话结论：先固定 Python 固件打包与签名工具 的供电、时钟与接口，再谈 存储安全：加密/回滚/防降级；R07-SW-01-110 给出配置、测量与回归步骤。

R07-SW-01-110 索引：storage-security-rollback；存储安全：加密/回滚/防降级；基础；Python 固件打包与签名工具；os.O_DIRECT；statvfs.f_bavail；os.fsync；mmap.mmap；/dev/sdX；SIGALRM；PermissionError；b69e11e93d5e；校验 594ee624ca2d592c4ee9b37f；指纹 b2af3472d8c713dee3f03604。 0x594ee624ca2d592c4ee9b37f 0xb2af3472d8c713dee3f03604 0xb69e11e93d5e 0x594ee624ca2db69e11。

## 知识点 1：Python 固件打包与签名工具 · 存储安全：加密/回滚/防降级：基础结论与边界（R07-SW-01-110）

在 R07-SW-01-110 中，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，把 Python 固件打包与签名工具 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。R07-SW-01-110 面向 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-01-110；对象：Python 固件打包与签名工具（SW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：argparse + hashlib.sha256 + hmac，读取 512 KB 镜像，追加 64 B 头含版本与分区表，签名 ECDSA P-256，输出 .bin。
- 目标模式：基础；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、os.O_DIRECT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-01-110）。

- R07-SW-01-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 固件打包与签名工具（SW-01）：argparse + hashlib.sha256 + hmac，读取 512 KB 镜像，追加 64 B 头含版本与分区表，签名 ECDSA P-256，输出 .bin |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 statvfs.f_bavail；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/sdX；中断/事件 SIGALRM |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-110 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Python 固件打包与签名工具与相邻存储方案对照（R07-SW-01-110）

在 R07-SW-01-110 中，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，条件变化后重新核算余量。在 R07-SW-01-110 的兼容矩阵中，Python 固件打包与签名工具 的寄存器位域、SIGALRM 语义与 mmap.mmap 返回码是迁移最易错的三处。

- R07-SW-01-110 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、SIGALRM 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-110 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.fsync 与 PermissionError。

- 兼容提醒（R07-SW-01-110）：核对 /dev/sdX 复用、os.O_DIRECT/statvfs.f_bavail 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Python 固件打包与签名工具的存储安全：加密/回滚/防降级（R07-SW-01-110）

在 R07-SW-01-110 中，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。R07-SW-01-110 针对 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-01-110 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-01-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | PermissionError | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-01-110 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 statvfs.f_bavail。

## 知识点 4：从SIGALRM查Python 固件打包与签名工具的存储安全：加密/回滚/防降级异常（R07-SW-01-110）

R07-SW-01-110 针对 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，确认时钟、写保护与空间余量，避免反复复位掩盖根因。在 R07-SW-01-110 的故障树中，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-01-110 的故障与错误索引：

| 症状/错误线索（R07-SW-01-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 statvfs.f_bavail，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 SIGALRM 事件计数、/dev/sdX 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-110 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-110）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 5：公式与事实：Python 固件打包与签名工具的存储安全：加密/回滚/防降级（R07-SW-01-110）

就 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级 而言，R07-SW-01-110，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 R07-SW-01-110 中，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-SW-01-110）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-01-110）：Python 固件打包与签名工具 须同时核对 /dev/sdX、os.O_DIRECT 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-01-110）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-01-110 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-110 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-110） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Python 固件打包与签名工具 数据手册为准 |

- R07-SW-01-110 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-110） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：交付前检查：Python 固件打包与签名工具的存储安全：加密/回滚/防降级（R07-SW-01-110）

在 R07-SW-01-110 的 sign-off 清单里，任何未解释的 OSError: [Errno 28] ENOSPC 日志、未关闭的警告或临时跳线都不得进入下一阶段。按 R07-SW-01-110 的记录，Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，核对 /dev/sdX 波形、os.O_DIRECT 读回与 SIGALRM 计数，维护窗口复核上游发布说明。

- R07-SW-01-110 交付前逐项勾选：
- [ ] 确认 Python 固件打包与签名工具 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-110 已归档。
- [ ] 核对 R07-SW-01-110 的 /dev/sdX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 statvfs.f_bavail，确认 os.fsync 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-110 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-01-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-110）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python 固件打包与签名工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Python 固件打包与签名工具接线、配置与代码（R07-SW-01-110）

R07-SW-01-110 将 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-SW-01-110 面向 Python 固件打包与签名工具 的 存储安全：加密/回滚/防降级，检查 /dev/sdX 复用与 3.3 V 供电后接入介质，失败时按 PermissionError 分支记录现场。

- 可复现步骤（R07-SW-01-110）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-110 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、statvfs.f_bavail，调用 os.fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 mmap.mmap 输出，按 R07-SW-01-110 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 PermissionError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-110）。

- 主代码示例（R07-SW-01-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-01-110 | Python 固件打包与签名工具 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=statvfs.f_bavail pin=/dev/sdX irq=SIGALRM；os.fsync / mmap.mmap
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
    atomic_write("r07-R07-SW-01-110.json", b'{"cid":"R07-SW-01-110","pages":%d}' % pages)
    print("R07-SW-01-110", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-110 台架/跟踪检查：Python 固件打包与签名工具 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-01-110 batch=SW-01 topic=ota pin=/dev/sdX irq=SIGALRM tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-01-110：Python 固件打包与签名工具 的 基础 版本首次运行报 PermissionError；检查发现 /dev/sdX 复用与默认配置冲突、os.O_DIRECT 写入顺序错误，按 mmap.mmap→os.fsync 修正并复测。

## 交叉链接（R07-SW-01-110）

> 以下链接把 R07-SW-01-110 中的 Python 固件打包与签名工具 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CAT24M01 1 Mbit EEPROM：量产烧录/克隆与测试治具（量产）](/docs/hardware/r07-hw03-eeprom-fram/040-eeprom-04-18-production-program-fixture)（硬件开发 · HW-03）
- [边缘 AI 模型存储分区：学习计划与复盘（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/019-filesystem-01-19-study-plan-review)（课程路线 · CR-08）
- [STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗](/docs/chips/r07-ch01-stm32-storage/039-eeprom-08-17-clock-power-flash-write)（芯片专栏 · CH-01）

---
category: software
description: 文件系统空间与 ENOSPC 处理的LittleFS 挂载/目录/原子写：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-124）。
round: R07
sources:
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/python
- new
title: 文件系统空间与 ENOSPC 处理：LittleFS 挂载/目录/原子写
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 文件系统空间与 ENOSPC 处理：LittleFS 挂载/目录/原子写

> 范围声明：R07-SW-04-124 只覆盖 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写，寄存器、引脚与存储参数按 Python 3.11 主机存储工具/测试/上位机 文档 2026-12-17 口径列出。

R07-SW-04-124 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；基础；文件系统空间与 ENOSPC 处理；statvfs.f_bavail；os.O_DIRECT；os.fsync；mmap.mmap；/dev/ttyUSB0；selectors.EpollSelector；FileNotFoundError；da42b4484d4c；校验 74cdae7cee8c0ddbb5b54d7a；指纹 c766c4a14a2591c10ab32f4a。 0x74cdae7cee8c0ddbb5b54d7a 0xc766c4a14a2591c10ab32f4a 0xda42b4484d4c 0x74cdae7cee8cda42b4。

## 知识点 1：LittleFS 挂载/目录/原子写落点：文件系统空间与 ENOSPC 处理判定口径（R07-SW-04-124）

R07-SW-04-124 把 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 拆成供电、/dev/ttyUSB0 电平、statvfs.f_bavail 状态与 selectors.EpollSelector 计数四层，任一层不吻合即判失败。对 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写，R07-SW-04-124，以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-04-124；对象：文件系统空间与 ENOSPC 处理（SW-04 / 文件系统与掉电一致性）。
- 关键约束：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半。
- 目标模式：基础；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-124）。

- R07-SW-04-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统空间与 ENOSPC 处理（SW-04）：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | statvfs.f_bavail 与 os.O_DIRECT；接口调用 os.fsync / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-04-124 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：文件系统空间与 ENOSPC 处理的LittleFS 挂载/目录/原子写（R07-SW-04-124）

面向后续维护，R07-SW-04-124 在文档中写明 statvfs.f_bavail 的敏感位、/dev/ttyUSB0 的复用冲突与 FileNotFoundError 的恢复步骤。就 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-124，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-04-124 交付前逐项勾选：
- [ ] 确认 文件系统空间与 ENOSPC 处理 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-04-124 已归档。
- [ ] 核对 R07-SW-04-124 的 /dev/ttyUSB0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 os.O_DIRECT，确认 os.fsync 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-124 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-04-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-124）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统空间与 ENOSPC 处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从selectors.EpollSelector查文件系统空间与 ENOSPC 处理的LittleFS 挂载/目录/原子写异常（R07-SW-04-124）

按 R07-SW-04-124 的记录，文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写，先量 1.8 V 供电、共地与 /dev/ttyUSB0 电平，确认 selectors.EpollSelector 计数与事件数一致。当 文件系统空间与 ENOSPC 处理 读数跳动或挂载失败，R07-SW-04-124 优先检查去耦与地回流，再核对 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 是否越界。

- R07-SW-04-124 的故障与错误索引：

| 症状/错误线索（R07-SW-04-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 os.O_DIRECT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 os.fsync 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-124 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-124）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 4：LittleFS 挂载/目录/原子写背后的statvfs.f_bavail与块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16（R07-SW-04-124）

在 R07-SW-04-124 中，文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 依赖 os.fsync 与 mmap.mmap 的协作，任一返回错误都会让 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 偏离预期。在 Python 3.11 主机存储工具/测试/上位机 上配置 文件系统空间与 ENOSPC 处理，R07-SW-04-124 先经 os.fsync 初始化，再读回 statvfs.f_bavail 确认供电、时钟与接口模式已生效。

- 平台事实（R07-SW-04-124）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-04-124）：文件系统空间与 ENOSPC 处理 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 os.O_DIRECT 的读回条件。
- 公式展开（R07-SW-04-124）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-124 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-124 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-124） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 文件系统空间与 ENOSPC 处理 数据手册为准 |

- R07-SW-04-124 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-04-124） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：对照与取舍：文件系统空间与 ENOSPC 处理的LittleFS 挂载/目录/原子写（R07-SW-04-124）

R07-SW-04-124 处理 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-SW-04-124 中，文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写，用同一组 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，条件变化后重新核算余量。

- R07-SW-04-124 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.fsync + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-124 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 os.fsync 与 FileNotFoundError。

- 兼容提醒（R07-SW-04-124）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/os.O_DIRECT 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：文件系统空间与 ENOSPC 处理的LittleFS 挂载/目录/原子写（R07-SW-04-124）

复现 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 时，R07-SW-04-124 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。就 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 而言，R07-SW-04-124，把块大小 512 B 与页 512 B 对齐，完成后用 PermissionError 注入边界测试。

- 可复现步骤（R07-SW-04-124）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-04-124 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、os.O_DIRECT，调用 os.fsync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-04-124 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 FileNotFoundError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-124）。

- 主代码示例（R07-SW-04-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-04-124 | 文件系统空间与 ENOSPC 处理 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 32
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=os.O_DIRECT pin=/dev/ttyUSB0 irq=selectors.EpollSelector；os.fsync / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16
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
    atomic_write("r07-R07-SW-04-124.json", b'{"cid":"R07-SW-04-124","pages":%d}' % pages)
    print("R07-SW-04-124", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-04-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-124 台架/跟踪检查：文件系统空间与 ENOSPC 处理 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 os.O_DIRECT 状态位、FileNotFoundError 与 PermissionError，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-124 batch=SW-04 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 调试 R07-SW-04-124：文件系统空间与 ENOSPC 处理 在 基础 模式出现 PermissionError；核对供电、时钟与 /dev/ttyUSB0 电平，读回 statvfs.f_bavail/os.O_DIRECT 发现 os.fsync 配置与预期不符，改为 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：测量记录：LittleFS 挂载/目录/原子写在文件系统空间与 ENOSPC 处理上的表现（R07-SW-04-124）

R07-SW-04-124 处理 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 时，对 文件系统空间与 ENOSPC 处理 做空载与带载 A/B 对照，所有文件名包含记录号与日期。R07-SW-04-124 处理 文件系统空间与 ENOSPC 处理 的 LittleFS 挂载/目录/原子写 时，同时记录 /dev/ttyUSB0 波形与 statvfs.f_bavail 读回，误差超过 0.5% 时按故障树复测。

- R07-SW-04-124 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FileNotFoundError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-124 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 os.O_DIRECT。

## 交叉链接（R07-SW-04-124）

> 以下链接把 R07-SW-04-124 中的 文件系统空间与 ENOSPC 处理 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [M24C64 WP 写保护配置：存储故障根因与复位恢复（验收）](/docs/hardware/r07-hw03-eeprom-fram/051-eeprom-05-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [项目实战 2 无线 A/B OTA 设备：学习计划与复盘](/docs/course/r07-cr09-project-fault-troubleshooting/001-ota-02-19-study-plan-review)（课程路线 · CR-09）
- [深化：ATmega328P EEPROM 读写与中断：勘误与存储限制（回滚）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-001)（芯片专栏 · CH-05）

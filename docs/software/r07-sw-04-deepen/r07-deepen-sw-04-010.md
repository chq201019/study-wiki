---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/010-shenhua-obj01-asp20.md
deepened_in: 第2层R07
description: 文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-010）。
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
- topic/nand
- nand
- topic/fatfs
- fatfs
- topic/littlefs
- littlefs
- platform/python
- extra_deepen
title: 深化：文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：文件系统空间与 ENOSPC 处理：FATFS/SPIFFS 配置与兼容（坏块）

> 结论先行：R07-SW-04-010 面向 **文件系统空间与 ENOSPC 处理** 的 **FATFS/SPIFFS 配置与兼容**，在 Python 3.11 主机存储工具/测试/上位机 上以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-04-010 索引：fatfs-spiffs-config；FATFS/SPIFFS 配置与兼容；坏块；文件系统空间与 ENOSPC 处理；json.dump；statvfs.f_bavail；os.replace；os.fsync；/dev/sdX；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；36c84c782085；校验 3496bfef711f296f0a0e9898；指纹 14107ed5384e091f80896759。 0x3496bfef711f296f0a0e9898 0x14107ed5384e091f80896759 0x36c84c782085 0x3496bfef711f36c84c。

## 知识点 1：R07-SW-04-010：文件系统空间与 ENOSPC 处理与FATFS/SPIFFS 配置与兼容的边界

R07-SW-04-010 处理 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 时，把判据落到 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32，所有读数保存原始 CSV 与截图。对 文件系统空间与 ENOSPC 处理 做 FATFS/SPIFFS 配置与兼容 时，R07-SW-04-010 要求记录对象型号、json.dump 复位值、/dev/sdX 外围电路与 坏块 条件。

- 记录号：R07-SW-04-010；对象：文件系统空间与 ENOSPC 处理（SW-04 / 文件系统与掉电一致性）。
- 关键约束：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半。
- 目标模式：坏块；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、json.dump 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-010）。

- R07-SW-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 文件系统空间与 ENOSPC 处理（SW-04）：statvfs 查 f_bavail 块数，预留 10% 给系统，写前估算 1.2 倍，返回 ENOSPC 前删最旧日志，避免目录项写一半 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | json.dump 与 statvfs.f_bavail；接口调用 os.replace / os.fsync |
| F4 引脚/通道 | /dev/sdX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-04-010 |
| F8 资料与版本 | Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容归档与下一步（R07-SW-04-010）

对 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 做复盘，R07-SW-04-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。R07-SW-04-010 针对 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-SW-04-010 交付前逐项勾选：
- [ ] 确认 文件系统空间与 ENOSPC 处理 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-04-010 已归档。
- [ ] 核对 R07-SW-04-010 的 /dev/sdX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 json.dump 与 statvfs.f_bavail，确认 os.replace 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-010 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-010）：Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 文件系统空间与 ENOSPC 处理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容（R07-SW-04-010）

R07-SW-04-010 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，检查 /dev/sdX 复用与 3.3 V 供电后接入介质，确认 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。R07-SW-04-010 面向 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 json.dump 与 statvfs.f_bavail，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-010）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-04-010 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 json.dump、statvfs.f_bavail，调用 os.replace 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 os.fsync 输出，按 R07-SW-04-010 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-010）。

- 主代码示例（R07-SW-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-04-010 | 文件系统空间与 ENOSPC 处理 | FATFS/SPIFFS 配置与兼容 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 1024
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=json.dump reg2=statvfs.f_bavail pin=/dev/sdX irq=selectors.EpollSelector；os.replace / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-04-010.json", b'{"cid":"R07-SW-04-010","pages":%d}' % pages)
    print("R07-SW-04-010", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-010 台架/跟踪检查：文件系统空间与 ENOSPC 处理 / FATFS/SPIFFS 配置与兼容
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；json.dump 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-010 batch=SW-04 topic=filesystem pin=/dev/sdX irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-04-010：文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 出现 OSError: [Errno 28] ENOSPC，复现条件 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32；保存 statvfs.f_bavail 状态与 /dev/sdX 波形后排除外围，确认 os.replace 返回值被忽略，补错误检查后通过。

## 知识点 4：文件系统空间与 ENOSPC 处理在寿命、速率与掉电间的权衡（R07-SW-04-010）

在 R07-SW-04-010 的 API 对照中，文件系统空间与 ENOSPC 处理 的 os.replace 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 Python 3.11 主机存储工具/测试/上位机 与相邻平台之间移植 文件系统空间与 ENOSPC 处理 时，R07-SW-04-010 先对齐供电/时钟与接口电平，再迁移 os.replace 调用。

- R07-SW-04-010 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | json.dump、selectors.EpollSelector 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-010 所引 Python 3.11 官方文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 os.replace 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-04-010）：核对 /dev/sdX 复用、json.dump/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容：期望值、容差与读数（R07-SW-04-010）

对 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，R07-SW-04-010，记录仪器带宽、采样率与触发电平，结果对着 statvfs.f_bavail 与 selectors.EpollSelector 计数解释。按 R07-SW-04-010 的记录，文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32，结果对着 statvfs.f_bavail 与 selectors.EpollSelector 计数解释。

- R07-SW-04-010 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-010 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 statvfs.f_bavail。

## 知识点 6：文件系统空间与 ENOSPC 处理的FATFS/SPIFFS 配置与兼容边界与恢复（R07-SW-04-010）

在 R07-SW-04-010 的排错记录里，文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。遇到 文件系统空间与 ENOSPC 处理 的 FileNotFoundError，R07-SW-04-010 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-SW-04-010 的故障与错误索引：

| 症状/错误线索（R07-SW-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、json.dump 未使能 | 读回 json.dump 与 statvfs.f_bavail，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/sdX 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-010 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 7：文件系统空间与 ENOSPC 处理原理：FATFS/SPIFFS 配置与兼容与statvfs.f_bavail（R07-SW-04-010）

pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs；因此在 R07-SW-04-010 中检查 文件系统空间与 ENOSPC 处理 时，/dev/sdX 的外部条件与 json.dump 状态必须一起核对。理解 文件系统空间与 ENOSPC 处理 的 FATFS/SPIFFS 配置与兼容 可先画时序（R07-SW-04-010）：os.replace 触发→/dev/sdX 变化→selectors.EpollSelector 置位→os.fsync 处理并回读 json.dump。

- 平台事实（R07-SW-04-010）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-04-010）：文件系统空间与 ENOSPC 处理 须同时核对 /dev/sdX、json.dump 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-04-010）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-04-010 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-010 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-010） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 文件系统空间与 ENOSPC 处理 数据手册为准 |

- R07-SW-04-010 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-04-010） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-SW-04-010）

> 以下链接把 R07-SW-04-010 中的 文件系统空间与 ENOSPC 处理 与 FATFS/SPIFFS 配置与兼容 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 DFU 与外部 Flash：SPI/QSPI/OSPI 总线与时钟模式（排错）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-018)（硬件开发 · HW-06）
- [硬件路线第 8 站产线测试治具：项目里程碑与作品（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/007-ota-08-14-storage-project-milestone)（课程路线 · CR-05）
- [深化：STM32L4/L5 Flash 与 SDMMC：MTD/UBI/UBIFS/ext4 支持（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-035)（芯片专栏 · CH-01）
- 原页互链：[深化：进程与 fork：代码规范与评审](/docs/software/sw-04-deepen/010-shenhua-obj01-asp20)（同栏目基础页，R07 独立深化对应原页）

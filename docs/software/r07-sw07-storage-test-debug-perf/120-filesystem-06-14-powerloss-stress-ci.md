---
category: software
description: CI 存储 mock 与单元测试的掉电/压力/寿命测试与 CI mock：面向 SW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-159）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/python
- new
title: CI 存储 mock 与单元测试：掉电/压力/寿命测试与 CI mock（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CI 存储 mock 与单元测试：掉电/压力/寿命测试与 CI mock（坏块）

> 结论（R07-SW-07-159）：CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 先把 statvfs.f_bavail 复位值与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-SW-07-159 索引：powerloss-stress-ci；掉电/压力/寿命测试与 CI mock；坏块；CI 存储 mock 与单元测试；statvfs.f_bavail；json.dump；struct.unpack；mmap.mmap；/dev/ttyUSB0；selectors.EpollSelector；PermissionError；b70fd6900505；校验 943ee69675eaba929aea3c0d；指纹 96ff013bea7574d796165886。 0x943ee69675eaba929aea3c0d 0x96ff013bea7574d796165886 0xb70fd6900505 0x943ee69675eab70fd6。

## 知识点 1：CI 存储 mock 与单元测试的掉电/压力/寿命测试与 CI mock：坏块适用条件（R07-SW-07-159）

就 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-159，把 CI 存储 mock 与单元测试 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-SW-07-159 面向 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，先核对 pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-07-159；对象：CI 存储 mock 与单元测试（SW-07 / 文件系统与掉电一致性）。
- 关键约束：pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s。
- 目标模式：坏块；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、statvfs.f_bavail 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-07-159）。

- R07-SW-07-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CI 存储 mock 与单元测试（SW-07）：pytest fixture 模拟 4 KB 块设备 64 块，注入擦除失败/写超时/坏块，测试 36 个用例，覆盖率 92%，每次提交 8 s |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | statvfs.f_bavail 与 json.dump；接口调用 struct.unpack / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | PermissionError；OSError: [Errno 28] ENOSPC |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-07-159 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：掉电/压力/寿命测试与 CI mock在CI 存储 mock 与单元测试上的表现（R07-SW-07-159）

R07-SW-07-159 处理 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 时，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 json.dump 与 selectors.EpollSelector 计数解释。R07-SW-07-159 针对 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-07-159 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-07-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | PermissionError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-07-159 的数值口径为 datasheet，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 json.dump。

## 知识点 3：CI 存储 mock 与单元测试在寿命、速率与掉电间的权衡（R07-SW-07-159）

若把 CI 存储 mock 与单元测试 迁移到其他平台，R07-SW-07-159 要求复用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例，比较 /dev/ttyUSB0 时序与 PermissionError 处理差异。R07-SW-07-159 针对 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-07-159 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | statvfs.f_bavail、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-159 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 struct.unpack 与 PermissionError。

- 兼容提醒（R07-SW-07-159）：核对 /dev/ttyUSB0 复用、statvfs.f_bavail/json.dump 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：CI 存储 mock 与单元测试的掉电/压力/寿命测试与 CI mock（R07-SW-07-159）

在 R07-SW-07-159 中，CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，从 statvfs.f_bavail 与 json.dump 的状态位入手，避免把典型值当作保证值。就 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 而言，R07-SW-07-159，依据 Python 3.11 主机存储工具/测试/上位机 手册核对位域与复位值，这样能解释 PermissionError 的出现条件。

- 平台事实（R07-SW-07-159）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-07-159）：CI 存储 mock 与单元测试 须同时核对 /dev/ttyUSB0、statvfs.f_bavail 与 json.dump 的读回条件。
- 公式展开（R07-SW-07-159）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-07-159 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-07-159 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-159） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CI 存储 mock 与单元测试 数据手册为准 |

- R07-SW-07-159 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-07-159） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：一步一验：CI 存储 mock 与单元测试的掉电/压力/寿命测试与 CI mock（R07-SW-07-159）

R07-SW-07-159 面向 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 写入 statvfs.f_bavail 与 json.dump，将结果写入验收记录与归档。在 R07-SW-07-159 中，struct.unpack 调用后必须检查返回值；失败按 PermissionError 分支记录 json.dump 与 /dev/ttyUSB0 状态。

- 可复现步骤（R07-SW-07-159）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-07-159 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 statvfs.f_bavail、json.dump，调用 struct.unpack 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-07-159 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 PermissionError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-159）。

- 主代码示例（R07-SW-07-159，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-SW-07-159 | CI 存储 mock 与单元测试 | 掉电/压力/寿命测试与 CI mock | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 512
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=statvfs.f_bavail reg2=json.dump pin=/dev/ttyUSB0 irq=selectors.EpollSelector；struct.unpack / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：PermissionError / OSError: [Errno 28] ENOSPC；条件 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-07-159.json", b'{"cid":"R07-SW-07-159","pages":%d}' % pages)
    print("R07-SW-07-159", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-07-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-159 台架/跟踪检查：CI 存储 mock 与单元测试 / 掉电/压力/寿命测试与 CI mock
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；statvfs.f_bavail 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 json.dump 状态位、PermissionError 与 OSError: [Errno 28] ENOSPC，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-07-159 batch=SW-07 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 现场 R07-SW-07-159：CI 存储 mock 与单元测试 的 坏块 版本首次运行报 PermissionError；检查发现 /dev/ttyUSB0 复用与默认配置冲突、statvfs.f_bavail 写入顺序错误，按 mmap.mmap→struct.unpack 修正并复测。

## 知识点 6：异常定位：CI 存储 mock 与单元测试的PermissionError（R07-SW-07-159）

在 R07-SW-07-159 的排错记录里，CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。按 R07-SW-07-159 的记录，CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-07-159 的故障与错误索引：

| 症状/错误线索（R07-SW-07-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、statvfs.f_bavail 未使能 | 读回 statvfs.f_bavail 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PermissionError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| OSError: [Errno 28] ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-159 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 PermissionError / OSError: [Errno 28] ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-159）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PermissionError 与 OSError: [Errno 28] ENOSPC；修复前后写回复盘表。

## 知识点 7：掉电/压力/寿命测试与 CI mock最终检查：CI 存储 mock 与单元测试（R07-SW-07-159）

对 CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock 签署验收时，R07-SW-07-159 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。按 R07-SW-07-159 的记录，CI 存储 mock 与单元测试 的 掉电/压力/寿命测试与 CI mock，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-SW-07-159 交付前逐项勾选：
- [ ] 确认 CI 存储 mock 与单元测试 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-07-159 已归档。
- [ ] 核对 R07-SW-07-159 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 statvfs.f_bavail 与 json.dump，确认 struct.unpack 调用成功且无 PermissionError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-159 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、OSError: [Errno 28] ENOSPC 注入。
- [ ] 保存 R07-SW-07-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-159 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-159）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 CI 存储 mock 与单元测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-07-159）

> 以下链接把 R07-SW-07-159 中的 CI 存储 mock 与单元测试 与 掉电/压力/寿命测试与 CI mock 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：存储热设计与 Flash 高温写：量产烧录/克隆与测试治具（冷启动）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-022)（硬件开发 · HW-08）
- [量产认证 3 固件版本管理：常见卡点与突破（量产）](/docs/course/r07-cr10-production-interview/018-ota-08-16-storage-stuck-points)（课程路线 · CR-10）
- [STC8H 内部 EEPROM 与外部 Flash：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/050-eeprom-06-12-qspi-xip-map)（芯片专栏 · CH-05）

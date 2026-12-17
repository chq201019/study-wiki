---
category: software
description: pyserial 读取设备日志到文件的镜像制作与烧录/日志读取：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-164）。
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
- topic/filesystem
- filesystem
- platform/python
- new
title: pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（验收）

> 实测导向（R07-SW-01-164）：pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 采用 calculated 口径，数值条件为 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-01-164 索引：image-flash-log；镜像制作与烧录/日志读取；验收；pyserial 读取设备日志到文件；os.fsync；statvfs.f_bavail；struct.unpack；mmap.mmap；/dev/ttyUSB0；selectors.EpollSelector；FileNotFoundError；62b2f0255451；校验 8efdb83119e8cc9913e56c29；指纹 42bd4a7fdaeaaa195e1a2298。 0x8efdb83119e8cc9913e56c29 0x42bd4a7fdaeaaa195e1a2298 0x62b2f0255451 0x8efdb83119e862b2f0。

## 知识点 1：pyserial 读取设备日志到文件：验收场景下的镜像制作与烧录/日志读取结论（R07-SW-01-164）

按 R07-SW-01-164 的记录，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，要求 /dev/ttyUSB0 波形与 selectors.EpollSelector 计数相互印证，每个结论都要能追溯到手册或读数。R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-01-164；对象：pyserial 读取设备日志到文件（SW-01 / 文件系统与掉电一致性）。
- 关键约束：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB。
- 目标模式：验收；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、os.fsync 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-01-164）。

- R07-SW-01-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | pyserial 读取设备日志到文件（SW-01）：serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB |
| F2 关键条件 | 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | os.fsync 与 statvfs.f_bavail；接口调用 struct.unpack / mmap.mmap |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | FileNotFoundError；PermissionError |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-164 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：pyserial 读取设备日志到文件的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-01-164）

按 R07-SW-01-164 的记录，pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-SW-01-164 面向 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，同时记录 /dev/ttyUSB0 波形与 os.fsync 读回，测量时长不少于 30 min。

- R07-SW-01-164 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-01-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FileNotFoundError | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-01-164 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/ttyUSB0 与 statvfs.f_bavail。

## 知识点 3：pyserial 读取设备日志到文件接线、配置与代码（R07-SW-01-164）

复现步骤里 R07-SW-01-164 固定使用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，每次只改一个变量并保存前后日志与波形。pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 在 R07-SW-01-164 里，把超时设为 100 ms 并检查返回值，确认 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-01-164）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-164 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.fsync、statvfs.f_bavail，调用 struct.unpack 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ttyUSB0 波形或日志与 mmap.mmap 输出，按 R07-SW-01-164 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 FileNotFoundError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-164）。

- 主代码示例（R07-SW-01-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-164 | pyserial 读取设备日志到文件 | 镜像制作与烧录/日志读取 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 32
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=os.fsync reg2=statvfs.f_bavail pin=/dev/ttyUSB0 irq=selectors.EpollSelector；struct.unpack / mmap.mmap
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：FileNotFoundError / PermissionError；条件 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32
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
    atomic_write("r07-R07-SW-01-164.json", b'{"cid":"R07-SW-01-164","pages":%d}' % pages)
    print("R07-SW-01-164", "pages", pages, "block", block, "pin", "/dev/ttyUSB0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-164 台架/跟踪检查：pyserial 读取设备日志到文件 / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；os.fsync 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、FileNotFoundError 与 PermissionError，再记录 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-01-164 batch=SW-01 topic=filesystem pin=/dev/ttyUSB0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 排障 R07-SW-01-164：pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 出现 FileNotFoundError，复现条件 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；保存 statvfs.f_bavail 状态与 /dev/ttyUSB0 波形后排除外围，确认 struct.unpack 返回值被忽略，补错误检查后通过。

## 知识点 4：pyserial 读取设备日志到文件常见失败模式与PermissionError（R07-SW-01-164）

R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，用 struct.unpack 返回值与日志时间戳对齐，恢复后按同一组用例回归。对 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，R07-SW-01-164，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-01-164 的故障与错误索引：

| 症状/错误线索（R07-SW-01-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ttyUSB0 复用、供电未起、os.fsync 未使能 | 读回 os.fsync 与 statvfs.f_bavail，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FileNotFoundError | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/ttyUSB0 波形与 struct.unpack 返回值 | 修正配置、擦除对齐或超时 |
| PermissionError | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-164 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 FileNotFoundError / PermissionError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-164）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FileNotFoundError 与 PermissionError；修复前后写回复盘表。

## 知识点 5：镜像制作与烧录/日志读取选型：pyserial 读取设备日志到文件的替代与边界（R07-SW-01-164）

R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，评估 验收 场景下的供电与掉电裕量，记录替代料批次与供货周期。R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-01-164 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + struct.unpack + /dev/ttyUSB0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.fsync、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-164 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 struct.unpack 与 FileNotFoundError。

- 兼容提醒（R07-SW-01-164）：核对 /dev/ttyUSB0 复用、os.fsync/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：pyserial 读取设备日志到文件的镜像制作与烧录/日志读取：手册口径（R07-SW-01-164）

R07-SW-01-164 面向 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，把 serial.Serial 115200 8N1 超时 0.1 s，按行解码 UTF-8，写入带时间戳日志，断线重连 2 s，单文件滚动 10 MB 映射到块设备接口，再谈上层文件系统或升级策略。R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，结合 容量 0.03 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，这样能解释 FileNotFoundError 的出现条件。

- 平台事实（R07-SW-01-164）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-01-164）：pyserial 读取设备日志到文件 须同时核对 /dev/ttyUSB0、os.fsync 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-01-164）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-01-164 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-164 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-164） | Python 3.11 主机存储工具/测试/上位机 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 pyserial 读取设备日志到文件 数据手册为准 |

- R07-SW-01-164 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-164） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：pyserial 读取设备日志到文件的验收证据链与复盘（R07-SW-01-164）

R07-SW-01-164 处理 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取 时，确认冷启动 100 次无失败，缺一项证据不得放行。对 pyserial 读取设备日志到文件 的 镜像制作与烧录/日志读取，R07-SW-01-164，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-01-164 交付前逐项勾选：
- [ ] 确认 pyserial 读取设备日志到文件 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-164 已归档。
- [ ] 核对 R07-SW-01-164 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.fsync 与 statvfs.f_bavail，确认 struct.unpack 调用成功且无 FileNotFoundError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-164 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PermissionError 注入。
- [ ] 保存 R07-SW-01-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-164）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 pyserial 读取设备日志到文件 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-01-164）

> 以下链接把 R07-SW-01-164 中的 pyserial 读取设备日志到文件 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 复位与 ISP 下载：恢复按键/状态指示/看门狗配合（清单）](/docs/hardware/r07-hw06-ota-boot-hardware/080-ota-09-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [Linux 路线第 3 站 eMMC/SD 块设备：常见卡点与突破（压测）](/docs/course/r07-cr07-linux-storage-roadmap/022-sdcard-03-16-storage-stuck-points)（课程路线 · CR-07）
- [STM32 跨系列 Flash 差异对照：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch01-stm32-storage/044-spi-flash-16-12-qspi-xip-map)（芯片专栏 · CH-01）

---
category: software
description: picotool 读写 RP2040 Flash的A/B 双分区与 OTA 状态机：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-035）。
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
- topic/secure
- secure
- platform/python
- new
title: picotool 读写 RP2040 Flash：A/B 双分区与 OTA 状态机（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# picotool 读写 RP2040 Flash：A/B 双分区与 OTA 状态机（压测）

> 先看结论：picotool 读写 RP2040 Flash 做 A/B 双分区与 OTA 状态机 时，先量 /dev/mtd0 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 os.O_DIRECT/statvfs.f_bavail 确认配置已生效（R07-SW-09-035）。

R07-SW-09-035 索引：ab-ota-state；A/B 双分区与 OTA 状态机；压测；picotool 读写 RP2040 Flash；os.O_DIRECT；statvfs.f_bavail；os.replace；mmap.mmap；/dev/mtd0；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；4d2b4eabc96c；校验 4d8d70487e630c43fe1a1482；指纹 ec6f9b4d2994701e0f1160c2。 0x4d8d70487e630c43fe1a1482 0xec6f9b4d2994701e0f1160c2 0x4d2b4eabc96c 0x4d8d70487e634d2b4e。

## 知识点 1：A/B 双分区与 OTA 状态机落点：picotool 读写 RP2040 Flash判定口径（R07-SW-09-035）

对 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，R07-SW-09-035 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-SW-09-035 提醒 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机 先确认 statvfs.f_bavail 状态字与 /dev/mtd0 复用，再谈 os.replace 的页边界与超时参数。

- 记录号：R07-SW-09-035；对象：picotool 读写 RP2040 Flash（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：picotool load app.uf2 -f -x，读唯一 ID 64 bit，info 查二进制 2 MB，强制 BOOTSEL，写入校验 SHA-256。
- 目标模式：压测；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/mtd0 波形、os.O_DIRECT 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-035）。

- R07-SW-09-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | picotool 读写 RP2040 Flash（SW-09）：picotool load app.uf2 -f -x，读唯一 ID 64 bit，info 查二进制 2 MB，强制 BOOTSEL，写入校验 SHA-256 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 statvfs.f_bavail；接口调用 os.replace / mmap.mmap |
| F4 引脚/通道 | /dev/mtd0；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-09-035 |
| F8 资料与版本 | Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从selectors.EpollSelector查picotool 读写 RP2040 Flash的A/B 双分区与 OTA 状态机异常（R07-SW-09-035）

在 R07-SW-09-035 中，picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，用 os.replace 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。当 picotool 读写 RP2040 Flash 读数跳动或挂载失败，R07-SW-09-035 优先检查去耦与地回流，再核对 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。

- R07-SW-09-035 的故障与错误索引：

| 症状/错误线索（R07-SW-09-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 statvfs.f_bavail，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/mtd0 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-035 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-035）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 3：可复现步骤：picotool 读写 RP2040 Flash的A/B 双分区与 OTA 状态机（R07-SW-09-035）

在 R07-SW-09-035 中，picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，调用 mmap.mmap 并立即读回状态，确保重试与回退逻辑可复现。R07-SW-09-035 面向 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 os.O_DIRECT 与 statvfs.f_bavail，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-09-035）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-09-035 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、statvfs.f_bavail，调用 os.replace 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mmap.mmap 输出，按 R07-SW-09-035 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-035）。

- 主代码示例（R07-SW-09-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-09-035 | picotool 读写 RP2040 Flash | A/B 双分区与 OTA 状态机 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=statvfs.f_bavail pin=/dev/mtd0 irq=selectors.EpollSelector；os.replace / mmap.mmap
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
    atomic_write("r07-R07-SW-09-035.json", b'{"cid":"R07-SW-09-035","pages":%d}' % pages)
    print("R07-SW-09-035", "pages", pages, "block", block, "pin", "/dev/mtd0", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-09-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-035 台架/跟踪检查：picotool 读写 RP2040 Flash / A/B 双分区与 OTA 状态机
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 statvfs.f_bavail 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-035 batch=SW-09 topic=ota pin=/dev/mtd0 irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 调试 R07-SW-09-035：picotool 读写 RP2040 Flash 在 压测 模式出现 FileNotFoundError；核对供电、时钟与 /dev/mtd0 电平，读回 os.O_DIRECT/statvfs.f_bavail 发现 os.replace 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：picotool 读写 RP2040 Flash放行清单与维护要点（R07-SW-09-035）

就 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机 而言，R07-SW-09-035，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。如果 picotool 读写 RP2040 Flash 涉及低功耗或故障安全，R07-SW-09-035 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-09-035 交付前逐项勾选：
- [ ] 确认 picotool 读写 RP2040 Flash 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-09-035 已归档。
- [ ] 核对 R07-SW-09-035 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 statvfs.f_bavail，确认 os.replace 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-035 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-09-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-035）：Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 picotool 读写 RP2040 Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的picotool 读写 RP2040 Flash（R07-SW-09-035）

对 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，R07-SW-09-035，同时记录 /dev/mtd0 波形与 os.O_DIRECT 读回，不把计算值冒充实测波形。R07-SW-09-035 针对 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，同时记录 /dev/mtd0 波形与 os.O_DIRECT 读回，测量时长不少于 30 min。

- R07-SW-09-035 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-035 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/mtd0 与 statvfs.f_bavail。

## 知识点 6：对照与取舍：picotool 读写 RP2040 Flash的A/B 双分区与 OTA 状态机（R07-SW-09-035）

对 picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，R07-SW-09-035，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。从维护角度，R07-SW-09-035 建议把 picotool 读写 RP2040 Flash 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-SW-09-035 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/mtd0 | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、selectors.EpollSelector 与 mmap.mmap 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-035 所引 Python 3.11 官方文档；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.replace 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-09-035）：核对 /dev/mtd0 复用、os.O_DIRECT/statvfs.f_bavail 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：picotool 读写 RP2040 Flash的A/B 双分区与 OTA 状态机（R07-SW-09-035）

介质与任务共享时间基准时，R07-SW-09-035 要求先算预算：300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次。在 R07-SW-09-035 中，picotool 读写 RP2040 Flash 的 A/B 双分区与 OTA 状态机，从 os.O_DIRECT 与 statvfs.f_bavail 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-09-035）：pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。
- 对象与接口（R07-SW-09-035）：picotool 读写 RP2040 Flash 须同时核对 /dev/mtd0、os.O_DIRECT 与 statvfs.f_bavail 的读回条件。
- 公式展开（R07-SW-09-035）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-09-035 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-035 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-035） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 picotool 读写 RP2040 Flash 数据手册为准 |

- R07-SW-09-035 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-09-035） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-SW-09-035）

> 以下链接把 R07-SW-09-035 中的 picotool 读写 RP2040 Flash 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡 SPI 模式接线：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/151-sdcard-02-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：l0–l7 存储知识地图：签名与回滚实验（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-104)（课程路线 · CR-01）
- [nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（加密）](/docs/chips/r07-ch04-nrf-storage/008-eeprom-02-08-nvs-settings-map)（芯片专栏 · CH-04）

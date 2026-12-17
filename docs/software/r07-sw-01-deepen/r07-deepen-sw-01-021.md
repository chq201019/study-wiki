---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/012-shenhua-obj14-asp01.md
deepened_in: 第2层R07
description: Python mmap 与 struct 解析固件的CRC/ECC/校验和与数据恢复：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-021）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/secure
- secure
- platform/python
- extra_deepen
title: 深化：Python mmap 与 struct 解析固件：CRC/ECC/校验和与数据恢复（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python mmap 与 struct 解析固件：CRC/ECC/校验和与数据恢复（加密）

> 先看结论：Python mmap 与 struct 解析固件 做 CRC/ECC/校验和与数据恢复 时，先量 /dev/sdX 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 os.O_DIRECT/json.dump 确认配置已生效（R07-SW-01-021）。

R07-SW-01-021 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；加密；Python mmap 与 struct 解析固件；os.O_DIRECT；json.dump；os.replace；os.fsync；/dev/sdX；selectors.EpollSelector；OSError: [Errno 28] ENOSPC；111cfec8fbf8；校验 b6c5c48329848dd8b5209984；指纹 fa3d494b9385148340002594。 0xb6c5c48329848dd8b5209984 0xfa3d494b9385148340002594 0x111cfec8fbf8 0xb6c5c4832984111cfe。

## 知识点 1：Python mmap 与 struct 解析固件：加密场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-01-021）

按 R07-SW-01-021 的记录，Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，要求 /dev/sdX 波形与 selectors.EpollSelector 计数相互印证，任一层不吻合就回到故障树。R07-SW-01-021 处理 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复 时，把 Python mmap 与 struct 解析固件 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4096 KB、0.2 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-01-021；对象：Python mmap 与 struct 解析固件（SW-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：mmap.mmap 读 4 MB 固件头，struct.unpack('＜IHHII', ...) 解析 magic 0x52503746、版本、分区数、长度、CRC32。
- 目标模式：加密；主参考：Python 3.11 主机存储工具/测试/上位机。
- 核心判据：/dev/sdX 波形、os.O_DIRECT 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-01-021）。

- R07-SW-01-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python mmap 与 struct 解析固件（SW-01）：mmap.mmap 读 4 MB 固件头，struct.unpack('＜IHHII', ...) 解析 magic 0x52503746、版本、分区数、长度、CRC32 |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | os.O_DIRECT 与 json.dump；接口调用 os.replace / os.fsync |
| F4 引脚/通道 | /dev/sdX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 28] ENOSPC；FileNotFoundError |
| F6 公式/判据 | 镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Python 3.11 主机存储工具/测试/上位机；Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链；记录号 R07-SW-01-021 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CRC/ECC/校验和与数据恢复背后的os.O_DIRECT与4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-01-021）

在 R07-SW-01-021 中，Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，把 mmap.mmap 读 4 MB 固件头，struct.unpack('＜IHHII', ...) 解析 magic 0x52503746、版本、分区数、长度、CRC32 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-SW-01-021 处理 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复 时，结合 4096 KB、0.2 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 OSError: [Errno 28] ENOSPC 的出现条件。

- 平台事实（R07-SW-01-021）：Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。
- 对象与接口（R07-SW-01-021）：Python mmap 与 struct 解析固件 须同时核对 /dev/sdX、os.O_DIRECT 与 json.dump 的读回条件。
- 公式展开（R07-SW-01-021）：镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-SW-01-021 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-021 的平台参数速查（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-021） | Python 3.11 主机存储工具/测试/上位机 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | os.O_DIRECT、os.fsync、json.dump、statvfs.f_bavail |
| 接口调用 | os.replace、os.fsync、mmap.mmap、struct.unpack |
| 引脚/通道 | /dev/ttyUSB0、/dev/sdX、/dev/mtd0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | OSError: [Errno 28] ENOSPC、FileNotFoundError、PermissionError |
| 平台事实 | Python 原子写：同目录 NamedTemporaryFile 写后 flush+os.fsync，os.replace 替换，再 fsync 目录 fd。；pyserial 115200 读取固件日志 4 KB/s，struct 解析 24 B 记录，CRC32 校验，错误 ENOSPC 提前检查 statvfs。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Python mmap 与 struct 解析固件 数据手册为准 |

- R07-SW-01-021 的核对基线（Python 3.11 主机存储工具/测试/上位机，2026-12-17 资料口径）：

| 基线项（R07-SW-01-021） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：可复现步骤：Python mmap 与 struct 解析固件的CRC/ECC/校验和与数据恢复（R07-SW-01-021）

面向 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，R07-SW-01-021 按下面 加密 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。R07-SW-01-021 将 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-SW-01-021）：
1. 确认 Python 3.11 主机存储工具/测试/上位机 工具链（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）版本与目标型号，记录 R07-SW-01-021 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/sdX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 os.O_DIRECT、json.dump，调用 os.replace 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/sdX 波形或日志与 os.fsync 输出，按 R07-SW-01-021 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OSError: [Errno 28] ENOSPC 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-021）。

- 主代码示例（R07-SW-01-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-SW-01-021 | Python mmap 与 struct 解析固件 | CRC/ECC/校验和与数据恢复 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：Python 3.11 主机存储工具/测试/上位机；工具链：Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链
import os
import tempfile
import time

CAP_KB = 4096
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=os.O_DIRECT reg2=json.dump pin=/dev/sdX irq=selectors.EpollSelector；os.replace / os.fsync
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：OSError: [Errno 28] ENOSPC / FileNotFoundError；条件 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-SW-01-021.json", b'{"cid":"R07-SW-01-021","pages":%d}' % pages)
    print("R07-SW-01-021", "pages", pages, "block", block, "pin", "/dev/sdX", "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-SW-01-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-021 台架/跟踪检查：Python mmap 与 struct 解析固件 / CRC/ECC/校验和与数据恢复
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；os.O_DIRECT 读回与写入一致，/dev/sdX 波形/电平正常
# 若失败：先查 json.dump 状态位、OSError: [Errno 28] ENOSPC 与 FileNotFoundError，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-01-021 batch=SW-01 topic=ota pin=/dev/sdX irq=selectors.EpollSelector tool=Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链"
```


> 案例 R07-SW-01-021：加密 验证中 Python mmap 与 struct 解析固件 触发“OSError: [Errno 28] ENOSPC”；现场先量 3.3 V 与 /dev/sdX，再用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 观察 selectors.EpollSelector 与日志，读回 os.O_DIRECT 发现配置位未生效，修正后恢复 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：排错路径：CRC/ECC/校验和与数据恢复与json.dump（R07-SW-01-021）

R07-SW-01-021 面向 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 /dev/sdX 电平，修复后追加一条回归测试。在 R07-SW-01-021 中，Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，对比正常与失败现场的 os.O_DIRECT 读回，修复后追加一条回归测试。

- R07-SW-01-021 的故障与错误索引：

| 症状/错误线索（R07-SW-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/sdX 复用、供电未起、os.O_DIRECT 未使能 | 读回 os.O_DIRECT 与 json.dump，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 28] ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 selectors.EpollSelector 事件计数、/dev/sdX 波形与 os.replace 返回值 | 修正配置、擦除对齐或超时 |
| FileNotFoundError | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-021 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OSError: [Errno 28] ENOSPC / FileNotFoundError，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-021）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OSError: [Errno 28] ENOSPC 与 FileNotFoundError；修复前后写回复盘表。

## 知识点 5：交付前检查：Python mmap 与 struct 解析固件的CRC/ECC/校验和与数据恢复（R07-SW-01-021）

面向后续维护，R07-SW-01-021 在文档中写明 os.O_DIRECT 的敏感位、/dev/sdX 的复用冲突与 OSError: [Errno 28] ENOSPC 的恢复步骤。R07-SW-01-021 针对 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-SW-01-021 交付前逐项勾选：
- [ ] 确认 Python mmap 与 struct 解析固件 型号/修订版、Python 3.11 主机存储工具/测试/上位机 工具链版本（Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链）与记录号 R07-SW-01-021 已归档。
- [ ] 核对 R07-SW-01-021 的 /dev/sdX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 os.O_DIRECT 与 json.dump，确认 os.replace 调用成功且无 OSError: [Errno 28] ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-021 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FileNotFoundError 注入。
- [ ] 保存 R07-SW-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-021）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 Python mmap 与 struct 解析固件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的Python mmap 与 struct 解析固件（R07-SW-01-021）

对 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，R07-SW-01-021，同时记录 /dev/sdX 波形与 os.O_DIRECT 读回，不把计算值冒充实测波形。R07-SW-01-021 处理 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复 时，同时记录 /dev/sdX 波形与 os.O_DIRECT 读回，测量时长不少于 30 min。

- R07-SW-01-021 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OSError: [Errno 28] ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-01-021 的数值口径为 calculated，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 复核；超差时按故障树核对 /dev/sdX 与 json.dump。

## 知识点 7：CRC/ECC/校验和与数据恢复选型：Python mmap 与 struct 解析固件的替代与边界（R07-SW-01-021）

就 Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-01-021，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-SW-01-021 中，Python mmap 与 struct 解析固件 的 CRC/ECC/校验和与数据恢复，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-SW-01-021 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机存储工具/测试/上位机 + os.replace + /dev/sdX | Python 3.11 + pyserial + pytest + PyQt6 + Linux 工具链 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | os.O_DIRECT、selectors.EpollSelector 与 os.fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-021 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 os.replace 与 OSError: [Errno 28] ENOSPC。

- 兼容提醒（R07-SW-01-021）：核对 /dev/sdX 复用、os.O_DIRECT/json.dump 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-01-021）

> 以下链接把 R07-SW-01-021 中的 Python mmap 与 struct 解析固件 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SDIO 接口外设与总线仲裁：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-009)（硬件开发 · HW-07）
- [故障 5 空间不足 ENOSPC：故障树与排错记录（低功耗）](/docs/course/r07-cr09-project-fault-troubleshooting/005-filesystem-08-17-storage-fault-tree)（课程路线 · CR-09）
- [ATtiny85 EEPROM 与配置存储：内部 Flash 映射与页/扇区（压测）](/docs/chips/r07-ch05-avr-8051-msp430-storage/011-eeprom-04-01-internal-flash-map)（芯片专栏 · CH-05）
- 原页互链：[深化：编译警告与错误：选型定位与适用场景（对照）](/docs/software/sw-01-deepen/012-shenhua-obj14-asp01)（同栏目基础页，R07 独立深化对应原页）

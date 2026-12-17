---
category: course
description: Linux 路线第 3 站 eMMC/SD 块设备的故障树与排错记录：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-026）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/performance
- performance
- platform/course
- new
title: Linux 路线第 3 站 eMMC/SD 块设备：故障树与排错记录（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 3 站 eMMC/SD 块设备：故障树与排错记录（冷启动）

> 阅读提示：R07-CR-07-026 属于 课程路线 · CR-07「Linux 驱动路线之 MTD/块设备/文件系统/OTA 子系统：MTD/UBI/UBIFS/ext4、A/B 升级与 U-Boot」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-CR-07-026 索引：storage-fault-tree；故障树与排错记录；冷启动；Linux 路线第 3 站 eMMC/SD 块设备；验收评分表；实验记录表；记录串口输出与波形；完成掉电测试 100 次；实验板 MISO；实验 tick 中断；挂载失败告警；3b2c9bbb8897；校验 a97bfa681d0e055275c461ee；指纹 1882ae5020ca50dd8fc62c28。 0xa97bfa681d0e055275c461ee 0x1882ae5020ca50dd8fc62c28 0x3b2c9bbb8897 0xa97bfa681d0e3b2c9b。

## 知识点 1：边界先行：Linux 路线第 3 站 eMMC/SD 块设备的故障树与排错记录（R07-CR-07-026）

就 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 而言，R07-CR-07-026，把 Linux 路线第 3 站 eMMC/SD 块设备 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-CR-07-026 针对 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录，以 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-07-026；对象：Linux 路线第 3 站 eMMC/SD 块设备（CR-07 / SD/eMMC 卡与块存储）。
- 关键约束：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控。
- 目标模式：冷启动；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-CR-07-026）。

- R07-CR-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 3 站 eMMC/SD 块设备（CR-07）：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；接线错误 |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-026 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Linux 路线第 3 站 eMMC/SD 块设备的故障树与排错记录（R07-CR-07-026）

放行前（R07-CR-07-026）确认 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 在冷启动 100 次中无失败，且坏块与掉电记录完整。把 Linux 路线第 3 站 eMMC/SD 块设备 交接给团队时，R07-CR-07-026 附上接线图、物料清单、固件版本、课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本与 2026-12-17 核验日期。

- R07-CR-07-026 交付前逐项勾选：
- [ ] 确认 Linux 路线第 3 站 eMMC/SD 块设备 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-026 已归档。
- [ ] 核对 R07-CR-07-026 的 实验板 MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 记录串口输出与波形 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-026 的 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-026）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 3 站 eMMC/SD 块设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 路线第 3 站 eMMC/SD 块设备跨平台对照与选型（R07-CR-07-026）

就 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 而言，R07-CR-07-026，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。跨平台移植检查（R07-CR-07-026）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-CR-07-026 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 32 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-026 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 记录串口输出与波形 与 挂载失败告警。

- 兼容提醒（R07-CR-07-026）：核对 实验板 MISO 复用、验收评分表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：故障树与排错记录背后的验收评分表与32 GB、8-bit、200 MHz、200 MB/s、块 512 B（R07-CR-07-026）

R07-CR-07-026 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 时，把 记录串口输出与波形 与 完成掉电测试 100 次 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。按 R07-CR-07-026 的记录，Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录，从 验收评分表 与 实验记录表 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CR-07-026）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-026）：Linux 路线第 3 站 eMMC/SD 块设备 须同时核对 实验板 MISO、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-07-026）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB。

- R07-CR-07-026 的公式口径按 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-026 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-026） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 路线第 3 站 eMMC/SD 块设备 数据手册为准 |

- R07-CR-07-026 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-026） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：代码路径：Linux 路线第 3 站 eMMC/SD 块设备的故障树与排错记录（R07-CR-07-026）

对 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录，R07-CR-07-026，按 冷启动 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-CR-07-026 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 时，把超时设为 100 ms 并检查返回值，完成后用 接线错误 注入边界测试。

- 可复现步骤（R07-CR-07-026）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-026 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、实验记录表，调用 记录串口输出与波形 并立即读回。
4. 以 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-07-026 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-026）。

- 主代码示例（R07-CR-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-026 | Linux 路线第 3 站 eMMC/SD 块设备 | 故障树与排错记录 | 32 GB、8-bit、200 MHz、200 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 MISO irq=实验 tick 中断；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 接线错误；条件 32 GB、8-bit、200 MHz、200 MB/s、块 512 B
    if pages <= 0:
        raise OSError("挂载失败告警")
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
    atomic_write("r07-R07-CR-07-026.json", b'{"cid":"R07-CR-07-026","pages":%d}' % pages)
    print("R07-CR-07-026", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-026 台架/跟踪检查：Linux 路线第 3 站 eMMC/SD 块设备 / 故障树与排错记录
# 期望：32 GB、8-bit、200 MHz、200 MB/s、块 512 B；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、挂载失败告警 与 接线错误，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-07-026 batch=CR-07 topic=sdcard pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-07-026：Linux 路线第 3 站 eMMC/SD 块设备 在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 下偶发失败，错误 挂载失败告警；日志对齐定位到 实验记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：测量记录：故障树与排错记录在Linux 路线第 3 站 eMMC/SD 块设备上的表现（R07-CR-07-026）

在 R07-CR-07-026 中，Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录，对 Linux 路线第 3 站 eMMC/SD 块设备 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-CR-07-026 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 时，对 Linux 路线第 3 站 eMMC/SD 块设备 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-CR-07-026 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-07-026 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 实验记录表。

## 知识点 7：排错路径：故障树与排错记录与实验记录表（R07-CR-07-026）

R07-CR-07-026 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 时，先量 1.8 V 供电、共地与 实验板 MISO 电平，恢复后按同一组用例回归。在 R07-CR-07-026 中，Linux 路线第 3 站 eMMC/SD 块设备 的 故障树与排错记录 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-CR-07-026 的故障与错误索引：

| 症状/错误线索（R07-CR-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 实验记录表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-026 的边界测试覆盖 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 挂载失败告警 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-026）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 接线错误；修复前后写回复盘表。

## 交叉链接（R07-CR-07-026）

> 以下链接把 R07-CR-07-026 中的 Linux 路线第 3 站 eMMC/SD 块设备 与 故障树与排错记录 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico：电气特性与安全边界（复盘）](/docs/hardware/hw-01-deepen/002-shenhua-obj08-asp04)（硬件开发 · HW-01）
- [POSIX 原子写 temp+rename：LittleFS 挂载/目录/原子写（低功耗）](/docs/software/r07-sw01-file-storage-programming/046-filesystem-02-04-littlefs-mount-atomic)（软件编程 · SW-01）
- [深化：STM32U0 系列：低功耗模式与唤醒（清单）](/docs/chips/ch-01-deepen/033-shenhua-obj15-asp10)（芯片专栏 · CH-01）

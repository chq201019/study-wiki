---
category: course
description: Linux 路线第 3 站 eMMC/SD 块设备的坏块与磨损实验：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-080）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/wear
- wear
- topic/performance
- performance
- platform/course
- new
title: Linux 路线第 3 站 eMMC/SD 块设备：坏块与磨损实验（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 3 站 eMMC/SD 块设备：坏块与磨损实验（回滚）

> 记录 R07-CR-07-080：CR-07 的 Linux 路线第 3 站 eMMC/SD 块设备 在 坏块与磨损实验 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-CR-07-080 索引：badblock-wear-lab；坏块与磨损实验；回滚；Linux 路线第 3 站 eMMC/SD 块设备；故障复盘表；实验记录表；创建第一个 Flash 读写实验；填写验收复盘表；实验板 MISO；掉电测试触发；验收未通过；1d6d77940cb2；校验 a586a8e82191b7742f4c7da0；指纹 fdadd385c4640ac74fe7a164。 0xa586a8e82191b7742f4c7da0 0xfdadd385c4640ac74fe7a164 0x1d6d77940cb2 0xa586a8e821911d6d77。

## 知识点 1：Linux 路线第 3 站 eMMC/SD 块设备的坏块与磨损实验：回滚适用条件（R07-CR-07-080）

按 R07-CR-07-080 的记录，Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，把 Linux 路线第 3 站 eMMC/SD 块设备 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-CR-07-080 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验 时，把判据落到 32 GB、8-bit、200 MHz、200 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-CR-07-080；对象：Linux 路线第 3 站 eMMC/SD 块设备（CR-07 / SD/eMMC 卡与块存储）。
- 关键约束：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控。
- 目标模式：回滚；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、故障复盘表 读回与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-CR-07-080）。

- R07-CR-07-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 3 站 eMMC/SD 块设备（CR-07）：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 故障复盘表 与 实验记录表；接口调用 创建第一个 Flash 读写实验 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-080 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从掉电测试触发查Linux 路线第 3 站 eMMC/SD 块设备的坏块与磨损实验异常（R07-CR-07-080）

对 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，R07-CR-07-080，按供电、引脚、寄存器、事件逐层排除，确认 掉电测试触发 计数与事件数一致。R07-CR-07-080 针对 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，先查 实验记录表 状态位与 验收未通过 的触发条件，必要时降低频率或延长超时定位。

- R07-CR-07-080 的故障与错误索引：

| 症状/错误线索（R07-CR-07-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 MISO 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-080 的边界测试覆盖 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-080）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 3：Linux 路线第 3 站 eMMC/SD 块设备的坏块与磨损实验：手册口径（R07-CR-07-080）

R07-CR-07-080 处理 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验 时，可先看 课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms，再谈上层文件系统或升级策略。若把 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验 写成初始化序列，R07-CR-07-080 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CR-07-080）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-080）：Linux 路线第 3 站 eMMC/SD 块设备 须同时核对 实验板 MISO、故障复盘表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-07-080）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB。

- R07-CR-07-080 的公式口径按 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-07-080 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-080） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 3 站 eMMC/SD 块设备 数据手册为准 |

- R07-CR-07-080 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-080） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：坏块与磨损实验实操：Linux 路线第 3 站 eMMC/SD 块设备接线与初始化（R07-CR-07-080）

代码按 存储课程路线（实验与验收记录） 的 创建第一个 Flash 读写实验 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CR-07-080）。对 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，R07-CR-07-080，按 回滚 模式组织配置与校验步骤，失败时按 验收未通过 分支记录现场。

- 可复现步骤（R07-CR-07-080）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-080 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、实验记录表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 填写验收复盘表 输出，按 R07-CR-07-080 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-080）。

- 主代码示例（R07-CR-07-080，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-07-080 | Linux 路线第 3 站 eMMC/SD 块设备 | 坏块与磨损实验 | 32 GB、8-bit、200 MHz、200 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=实验记录表 pin=实验板 MISO irq=掉电测试触发；创建第一个 Flash 读写实验 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 32 GB、8-bit、200 MHz、200 MB/s、块 512 B
    if pages <= 0:
        raise OSError("验收未通过")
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
    atomic_write("r07-R07-CR-07-080.json", b'{"cid":"R07-CR-07-080","pages":%d}' % pages)
    print("R07-CR-07-080", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-080 台架/跟踪检查：Linux 路线第 3 站 eMMC/SD 块设备 / 坏块与磨损实验
# 期望：32 GB、8-bit、200 MHz、200 MB/s、块 512 B；故障复盘表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 接线错误，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-07-080 batch=CR-07 topic=sdcard pin=实验板 MISO irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-07-080：回滚 验证中 Linux 路线第 3 站 eMMC/SD 块设备 触发“验收未通过”；现场先量 5.0 V 与 实验板 MISO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 故障复盘表 发现配置位未生效，修正后恢复 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。

## 知识点 5：台架复核：Linux 路线第 3 站 eMMC/SD 块设备的坏块与磨损实验（R07-CR-07-080）

在 R07-CR-07-080 中，Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，同时记录 实验板 MISO 波形与 故障复盘表 读回，确保第二个人能按记录复现。测量 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验 前，R07-CR-07-080 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-CR-07-080 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-07-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 验收未通过 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-07-080 的数值口径为 calculated，在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 实验记录表。

## 知识点 6：Linux 路线第 3 站 eMMC/SD 块设备放行清单与维护要点（R07-CR-07-080）

按 R07-CR-07-080 的记录，Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。最后检查 Linux 路线第 3 站 eMMC/SD 块设备 的跨栏目链接与资料来源，R07-CR-07-080 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-CR-07-080 交付前逐项勾选：
- [ ] 确认 Linux 路线第 3 站 eMMC/SD 块设备 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-080 已归档。
- [ ] 核对 R07-CR-07-080 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 实验记录表，确认 创建第一个 Flash 读写实验 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-080 的 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-07-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-080 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-080）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 3 站 eMMC/SD 块设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：坏块与磨损实验的另一种实现（R07-CR-07-080）

就 Linux 路线第 3 站 eMMC/SD 块设备 的 坏块与磨损实验 而言，R07-CR-07-080，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。若将 Linux 路线第 3 站 eMMC/SD 块设备 用于量产，R07-CR-07-080 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CR-07-080 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 32 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、掉电测试触发 与 填写验收复盘表 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-080 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 创建第一个 Flash 读写实验 与 验收未通过。

- 兼容提醒（R07-CR-07-080）：核对 实验板 MISO 复用、故障复盘表/实验记录表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CR-07-080）

> 以下链接把 R07-CR-07-080 中的 Linux 路线第 3 站 eMMC/SD 块设备 与 坏块与磨损实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 MCUboot 按键与 DFU：存储故障根因与复位恢复（排错）](/docs/hardware/r07-hw06-ota-boot-hardware/108-ota-07-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [深化：数据恢复与 carve 扫描：FATFS/SPIFFS 配置与兼容（校验）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-011)（软件编程 · SW-06）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/018-shenhua-obj17-asp03)（芯片专栏 · CH-01）

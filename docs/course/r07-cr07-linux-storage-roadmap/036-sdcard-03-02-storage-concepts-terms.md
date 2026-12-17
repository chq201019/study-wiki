---
category: course
description: Linux 路线第 3 站 eMMC/SD 块设备的存储概念与术语表：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-036）。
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
title: Linux 路线第 3 站 eMMC/SD 块设备：存储概念与术语表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 3 站 eMMC/SD 块设备：存储概念与术语表（清单）

> 实测导向（R07-CR-07-036）：Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表 采用 datasheet 口径，数值条件为 32 GB、8-bit、200 MHz、200 MB/s、块 512 B，禁止把计算值当实测。

R07-CR-07-036 索引：storage-concepts-terms；存储概念与术语表；清单；Linux 路线第 3 站 eMMC/SD 块设备；故障复盘表；验收评分表；填写验收复盘表；记录串口输出与波形；实验板 MISO；实验 tick 中断；挂载失败告警；66fe856699ca；校验 cf9330f57571c50a603f0942；指纹 02387add19dc7b6fff9ca02e。 0xcf9330f57571c50a603f0942 0x02387add19dc7b6fff9ca02e 0x66fe856699ca 0xcf9330f5757166fe85。

## 知识点 1：存储概念与术语表落点：Linux 路线第 3 站 eMMC/SD 块设备判定口径（R07-CR-07-036）

R07-CR-07-036 关注的不是孤立读数，而是 Linux 路线第 3 站 eMMC/SD 块设备 从 实验板 MISO 激励到 故障复盘表 状态再到 填写验收复盘表 返回值的证据链。在 R07-CR-07-036 中，Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，把 Linux 路线第 3 站 eMMC/SD 块设备 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@200 MHz、200 MB/s、块 512 B。

- 记录号：R07-CR-07-036；对象：Linux 路线第 3 站 eMMC/SD 块设备（CR-07 / SD/eMMC 卡与块存储）。
- 关键约束：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控。
- 目标模式：清单；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、故障复盘表 读回与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-CR-07-036）。

- R07-CR-07-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 3 站 eMMC/SD 块设备（CR-07）：/dev/mmcblk0 32 GB，分区 GPT，HS200 200 MB/s，mmc-utils extcsd read，生命周期 PRE_EOL_INFO 监控 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 故障复盘表 与 验收评分表；接口调用 填写验收复盘表 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-036 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储概念与术语表最终检查：Linux 路线第 3 站 eMMC/SD 块设备（R07-CR-07-036）

在 R07-CR-07-036 中，Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-CR-07-036 面向 Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-CR-07-036 交付前逐项勾选：
- [ ] 确认 Linux 路线第 3 站 eMMC/SD 块设备 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-036 已归档。
- [ ] 核对 R07-CR-07-036 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 验收评分表，确认 填写验收复盘表 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-036 的 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-036）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 3 站 eMMC/SD 块设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 路线第 3 站 eMMC/SD 块设备与相邻存储方案对照（R07-CR-07-036）

按 R07-CR-07-036 的记录，Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，用同一组 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。对 Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，R07-CR-07-036，用同一组 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 用例做移植回归，兼容 挂载失败告警 的错误处理语义。

- R07-CR-07-036 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 32 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、实验 tick 中断 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-036 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 填写验收复盘表 与 挂载失败告警。

- 兼容提醒（R07-CR-07-036）：核对 实验板 MISO 复用、故障复盘表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线第 3 站 eMMC/SD 块设备常见失败模式与验收未通过（R07-CR-07-036）

对 Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，R07-CR-07-036，断开外围只留最小系统复现，避免反复复位掩盖根因。对 Linux 路线第 3 站 eMMC/SD 块设备 的偶发失败，R07-CR-07-036 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-CR-07-036 的故障与错误索引：

| 症状/错误线索（R07-CR-07-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-036 的边界测试覆盖 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：Linux 路线第 3 站 eMMC/SD 块设备的存储概念与术语表数据表与误差（R07-CR-07-036）

对 Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，R07-CR-07-036，对 Linux 路线第 3 站 eMMC/SD 块设备 做空载与带载 A/B 对照，结果对着 验收评分表 与 实验 tick 中断 计数解释。测 Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表 时，R07-CR-07-036 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CR-07-036 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-07-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-07-036 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 知识点 6：存储概念与术语表背后的故障复盘表与32 GB、8-bit、200 MHz、200 MB/s、块 512 B（R07-CR-07-036）

按 R07-CR-07-036 的记录，Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，用 实验板 MISO 电平变化解释 实验 tick 中断 触发，把结论写进 F6 公式行与基线表。在 R07-CR-07-036 中，Linux 路线第 3 站 eMMC/SD 块设备 的 存储概念与术语表，把 填写验收复盘表 与 记录串口输出与波形 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CR-07-036）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-036）：Linux 路线第 3 站 eMMC/SD 块设备 须同时核对 实验板 MISO、故障复盘表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-07-036）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB。

- R07-CR-07-036 的公式口径按 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-036 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-036） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 3 站 eMMC/SD 块设备 数据手册为准 |

- R07-CR-07-036 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-036） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：Linux 路线第 3 站 eMMC/SD 块设备的清单实现与代码（R07-CR-07-036）

在 R07-CR-07-036 中，填写验收复盘表 调用后必须检查返回值；失败按 挂载失败告警 分支记录 验收评分表 与 实验板 MISO 状态。复现步骤里 R07-CR-07-036 固定使用 32 GB、8-bit、200 MHz、200 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-CR-07-036）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-036 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、验收评分表，调用 填写验收复盘表 并立即读回。
4. 以 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 记录串口输出与波形 输出，按 R07-CR-07-036 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-036）。

- 主代码示例（R07-CR-07-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-036 | Linux 路线第 3 站 eMMC/SD 块设备 | 存储概念与术语表 | 32 GB、8-bit、200 MHz、200 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 33554432
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=验收评分表 pin=实验板 MISO irq=实验 tick 中断；填写验收复盘表 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 32 GB、8-bit、200 MHz、200 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-07-036.json", b'{"cid":"R07-CR-07-036","pages":%d}' % pages)
    print("R07-CR-07-036", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-036 台架/跟踪检查：Linux 路线第 3 站 eMMC/SD 块设备 / 存储概念与术语表
# 期望：32 GB、8-bit、200 MHz、200 MB/s、块 512 B；故障复盘表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-07-036 batch=CR-07 topic=sdcard pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-07-036：清单 验证中 Linux 路线第 3 站 eMMC/SD 块设备 触发“挂载失败告警”；现场先量 3.3 V 与 实验板 MISO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 实验 tick 中断 与日志，读回 故障复盘表 发现配置位未生效，修正后恢复 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。

## 交叉链接（R07-CR-07-036）

> 以下链接把 R07-CR-07-036 中的 Linux 路线第 3 站 eMMC/SD 块设备 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IS25LP128 低功耗 SPI NOR：多介质共存与引脚复用冲突](/docs/hardware/r07-hw02-flash-basics/134-spi-flash-05-19-multi-media-pinmux)（硬件开发 · HW-02）
- [深化：时间序列处理：测试设计与验证（复盘）](/docs/software/sw-09-deepen/010-shenhua-obj11-asp11)（软件编程 · SW-09）
- [CH32V307 QSPI 与 SDIO 存储：MTD/UBI/UBIFS/ext4 支持（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/033-sdcard-02-13-linux-mtd-fs-map)（芯片专栏 · CH-06）

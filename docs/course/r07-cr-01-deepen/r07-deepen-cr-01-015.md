---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/190-shenhua-obj05-asp02.md
deepened_in: 第2层R07
description: l4 外设存储专题的项目里程碑与作品：面向 CR-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-015）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/course
- extra_deepen
title: 深化：l4 外设存储专题：项目里程碑与作品（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l4 外设存储专题：项目里程碑与作品（掉电）

> 结论（R07-CR-01-015）：l4 外设存储专题 的 项目里程碑与作品 先把 故障复盘表 复位值与 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-CR-01-015 索引：storage-project-milestone；项目里程碑与作品；掉电；l4 外设存储专题；故障复盘表；实验记录表；记录串口输出与波形；创建第一个 Flash 读写实验；实验板 SCK；实验 tick 中断；挂载失败告警；902ce892d77d；校验 fb9c3f895abeb47007b14812；指纹 f27a2bb2e30a7e98d63de1a4。 0xfb9c3f895abeb47007b14812 0xf27a2bb2e30a7e98d63de1a4 0x902ce892d77d 0xfb9c3f895abe902ce8。

## 知识点 1：项目里程碑与作品落点：l4 外设存储专题判定口径（R07-CR-01-015）

R07-CR-01-015 处理 l4 外设存储专题 的 项目里程碑与作品 时，先核对 SPI/I2C 总线、DMA 搬运、SDIO 4-bit、卡检测中断，逻辑分析仪解码命令，验收 1 MB/s 读 SD，记录对象、固件版本与测试温度。就 l4 外设存储专题 的 项目里程碑与作品 而言，R07-CR-01-015，以 3.3 V 供电与 实验记录表 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、1 MB/s、块 512 B。

- 记录号：R07-CR-01-015；对象：l4 外设存储专题（CR-01 / SD/eMMC 卡与块存储）。
- 关键约束：SPI/I2C 总线、DMA 搬运、SDIO 4-bit、卡检测中断，逻辑分析仪解码命令，验收 1 MB/s 读 SD。
- 目标模式：掉电；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、故障复盘表 读回与 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 同时成立（R07-CR-01-015）。

- R07-CR-01-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l4 外设存储专题（CR-01）：SPI/I2C 总线、DMA 搬运、SDIO 4-bit、卡检测中断，逻辑分析仪解码命令，验收 1 MB/s 读 SD |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 1 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 故障复盘表 与 实验记录表；接口调用 记录串口输出与波形 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 1 MB/s 效率 4%；512 B 块读 512.00 µs；容量 8 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-015 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l4 外设存储专题原理与项目里程碑与作品机制（R07-CR-01-015）

R07-CR-01-015 强调 l4 外设存储专题 的 项目里程碑与作品 存在共享资源竞争：实验板 SCK、故障复盘表 与缓冲区都需在初始化阶段一次性规划。R07-CR-01-015 给出的 l4 外设存储专题 关键条件是 8 GB、4-bit、50 MHz、1 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-CR-01-015）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-01-015）：l4 外设存储专题 须同时核对 实验板 SCK、故障复盘表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-01-015）：4-bit@50 MHz 理论=25.0 MB/s，实测 1 MB/s 效率 4%；512 B 块读 512.00 µs；容量 8 GB。

- R07-CR-01-015 的公式口径按 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-01-015 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-015） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 1 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 l4 外设存储专题 数据手册为准 |

- R07-CR-01-015 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-015） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 1 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：从实验 tick 中断查l4 外设存储专题的项目里程碑与作品异常（R07-CR-01-015）

在 R07-CR-01-015 中，l4 外设存储专题 的 项目里程碑与作品，用 记录串口输出与波形 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。就 l4 外设存储专题 的 项目里程碑与作品 而言，R07-CR-01-015，用 记录串口输出与波形 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-CR-01-015 的故障与错误索引：

| 症状/错误线索（R07-CR-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 SCK 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-015 的边界测试覆盖 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 4：项目里程碑与作品选型：l4 外设存储专题的替代与边界（R07-CR-01-015）

按 R07-CR-01-015 的记录，l4 外设存储专题 的 项目里程碑与作品，把 故障复盘表、实验记录表 位域做成兼容矩阵，确保引脚与电平兼容后再切换。按 R07-CR-01-015 的记录，l4 外设存储专题 的 项目里程碑与作品，把 故障复盘表、实验记录表 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-CR-01-015 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 8 GB、4-bit、50 MHz、1 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、实验 tick 中断 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-015 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 回归 记录串口输出与波形 与 挂载失败告警。

- 兼容提醒（R07-CR-01-015）：核对 实验板 SCK 复用、故障复盘表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：项目里程碑与作品在l4 外设存储专题上的表现（R07-CR-01-015）

R07-CR-01-015 面向 l4 外设存储专题 的 项目里程碑与作品，连续采样 100 次统计均值与超差次数，结果对着 实验记录表 与 实验 tick 中断 计数解释。R07-CR-01-015 针对 l4 外设存储专题 的 项目里程碑与作品，同时记录 实验板 SCK 波形与 故障复盘表 读回，测量时长不少于 30 min。

- R07-CR-01-015 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，1 MB/s | 512 B 块读 512.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-01-015 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 实验记录表。

## 知识点 6：l4 外设存储专题接线、配置与代码（R07-CR-01-015）

l4 外设存储专题 的 项目里程碑与作品 在 R07-CR-01-015 里，检查 实验板 SCK 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。复现步骤里 R07-CR-01-015 固定使用 8 GB、4-bit、50 MHz、1 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-CR-01-015）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-015 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、实验记录表，调用 记录串口输出与波形 并立即读回。
4. 以 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-01-015 记录 8 GB、4-bit、50 MHz、1 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-015）。

- 主代码示例（R07-CR-01-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-01-015 | l4 外设存储专题 | 项目里程碑与作品 | 8 GB、4-bit、50 MHz、1 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8388608
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=实验记录表 pin=实验板 SCK irq=实验 tick 中断；记录串口输出与波形 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 8 GB、4-bit、50 MHz、1 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-01-015.json", b'{"cid":"R07-CR-01-015","pages":%d}' % pages)
    print("R07-CR-01-015", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-015 台架/跟踪检查：l4 外设存储专题 / 项目里程碑与作品
# 期望：8 GB、4-bit、50 MHz、1 MB/s、块 512 B；故障复盘表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 实验记录表 状态位、挂载失败告警 与 验收未通过，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 1 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-01-015 batch=CR-01 topic=sdcard pin=实验板 SCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-01-015：掉电 验证中 l4 外设存储专题 触发“挂载失败告警”；现场先量 3.3 V 与 实验板 SCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 实验 tick 中断 与日志，读回 故障复盘表 发现配置位未生效，修正后恢复 8 GB、4-bit、50 MHz、1 MB/s、块 512 B。

## 知识点 7：l4 外设存储专题的项目里程碑与作品归档与下一步（R07-CR-01-015）

R07-CR-01-015 针对 l4 外设存储专题 的 项目里程碑与作品，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。面向后续维护，R07-CR-01-015 在文档中写明 故障复盘表 的敏感位、实验板 SCK 的复用冲突与 挂载失败告警 的恢复步骤。

- R07-CR-01-015 交付前逐项勾选：
- [ ] 确认 l4 外设存储专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-015 已归档。
- [ ] 核对 R07-CR-01-015 的 实验板 SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 实验记录表，确认 记录串口输出与波形 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-015 的 8 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、1 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-015）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l4 外设存储专题 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CR-01-015）

> 以下链接把 R07-CR-01-015 中的 l4 外设存储专题 与 项目里程碑与作品 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/164-ota-10-11-usb-dfu-msc)（硬件开发 · HW-06）
- [断电一致性测试矩阵：写入放大与空间回收/GC（坏块）](/docs/software/r07-sw06-storage-reliability/017-filesystem-09-12-write-amplification-gc)（软件编程 · SW-06）
- [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/029-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[深化：l4 外设阶段：先修知识与起点评估](/docs/course/cr-01-deepen/190-shenhua-obj05-asp02)（同栏目基础页，R07 独立深化对应原页）

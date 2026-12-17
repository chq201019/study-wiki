---
category: course
description: 存储路线第 3 站 SD/eMMC的坏块与磨损实验：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-04-048）。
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
- cr-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/wear
- wear
- topic/performance
- performance
- platform/course
- new
title: 存储路线第 3 站 SD/eMMC：坏块与磨损实验（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 3 站 SD/eMMC：坏块与磨损实验（坏块）

> 一句话结论：先固定 存储路线第 3 站 SD/eMMC 的供电、时钟与接口，再谈 坏块与磨损实验；R07-CR-04-048 给出配置、测量与回归步骤。

R07-CR-04-048 索引：badblock-wear-lab；坏块与磨损实验；坏块；存储路线第 3 站 SD/eMMC；验收评分表；接线检查表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 SCK；掉电测试触发；验收未通过；ccad64b3010a；校验 c68c7492d35037117f6b017e；指纹 466f2b8a655dfd865a694537。 0xc68c7492d35037117f6b017e 0x466f2b8a655dfd865a694537 0xccad64b3010a 0xc68c7492d350ccad64。

## 知识点 1：坏块与磨损实验落点：存储路线第 3 站 SD/eMMC判定口径（R07-CR-04-048）

对 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，R07-CR-04-048，以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。R07-CR-04-048 针对 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-04-048；对象：存储路线第 3 站 SD/eMMC（CR-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验。
- 目标模式：坏块；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、验收评分表 读回与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-CR-04-048）。

- R07-CR-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 3 站 SD/eMMC（CR-04）：SDIO 4-bit 50 MHz、FAT32、卡检测、eMMC HS200，20 MB/s 读取实验 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-04-048 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：坏块与磨损实验最终检查：存储路线第 3 站 SD/eMMC（R07-CR-04-048）

验收 存储路线第 3 站 SD/eMMC 时，R07-CR-04-048 至少检查 实验板 SCK 波形、验收评分表 读回、掉电测试触发 计数、文件系统状态与日志五类证据。在 R07-CR-04-048 的最终归档中，存储路线第 3 站 SD/eMMC 的 坏块与磨损实验 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-CR-04-048 交付前逐项勾选：
- [ ] 确认 存储路线第 3 站 SD/eMMC 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-04-048 已归档。
- [ ] 核对 R07-CR-04-048 的 实验板 SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 填写验收复盘表 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-04-048 的 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-04-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-04-048）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储路线第 3 站 SD/eMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：存储路线第 3 站 SD/eMMC的坏块与磨损实验边界与恢复（R07-CR-04-048）

对 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验 看门狗复位，R07-CR-04-048 保存复位源寄存器与心跳位图，定位未喂狗的任务。按 R07-CR-04-048 的记录，存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，先量 1.8 V 供电、共地与 实验板 SCK 电平，记录恢复时间与损失数据范围。

- R07-CR-04-048 的故障与错误索引：

| 症状/错误线索（R07-CR-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 接线检查表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 SCK 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-04-048 的边界测试覆盖 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-04-048）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 4：存储路线第 3 站 SD/eMMC的坏块与磨损实验实测与复核（R07-CR-04-048）

对 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，R07-CR-04-048，对 存储路线第 3 站 SD/eMMC 做空载与带载 A/B 对照，结果对着 接线检查表 与 掉电测试触发 计数解释。就 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验 而言，R07-CR-04-048，连续采样 100 次统计均值与超差次数，结果对着 接线检查表 与 掉电测试触发 计数解释。

- R07-CR-04-048 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 验收未通过 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-04-048 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 接线检查表。

## 知识点 5：存储路线第 3 站 SD/eMMC跨平台对照与选型（R07-CR-04-048）

若把 存储路线第 3 站 SD/eMMC 迁移到其他平台，R07-CR-04-048 要求复用同一组 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 用例，比较 实验板 SCK 时序与 验收未通过 处理差异。按 R07-CR-04-048 的记录，存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，把 验收评分表、接线检查表 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-CR-04-048 的跨平台与替代方案对照：

| 对照维度（R07-CR-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 8 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、掉电测试触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-04-048 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 填写验收复盘表 与 验收未通过。

- 兼容提醒（R07-CR-04-048）：核对 实验板 SCK 复用、验收评分表/接线检查表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 6：从验收评分表看存储路线第 3 站 SD/eMMC的坏块与磨损实验（R07-CR-04-048）

在 存储课程路线（实验与验收记录） 上配置 存储路线第 3 站 SD/eMMC，R07-CR-04-048 先经 填写验收复盘表 初始化，再读回 验收评分表 确认供电、时钟与接口模式已生效。在 R07-CR-04-048 中，存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，结合 4-bit@50 MHz、20 MB/s、块 512 B 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-CR-04-048）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-04-048）：存储路线第 3 站 SD/eMMC 须同时核对 实验板 SCK、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-04-048）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 8 GB。

- R07-CR-04-048 的公式口径按 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-04-048 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-04-048） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储路线第 3 站 SD/eMMC 数据手册为准 |

- R07-CR-04-048 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-04-048） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：可复现步骤：存储路线第 3 站 SD/eMMC的坏块与磨损实验（R07-CR-04-048）

存储路线第 3 站 SD/eMMC 的 坏块与磨损实验 在 R07-CR-04-048 里，先执行 填写验收复盘表 完成最小初始化，将结果写入验收记录与归档。R07-CR-04-048 针对 存储路线第 3 站 SD/eMMC 的 坏块与磨损实验，把块大小 512 B 与页 512 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-04-048）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-04-048 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、接线检查表，调用 填写验收复盘表 并立即读回。
4. 以 8 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-04-048 记录 8 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-04-048）。

- 主代码示例（R07-CR-04-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-04-048 | 存储路线第 3 站 SD/eMMC | 坏块与磨损实验 | 8 GB、4-bit、50 MHz、20 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8388608
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 SCK irq=掉电测试触发；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 8 GB、4-bit、50 MHz、20 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-04-048.json", b'{"cid":"R07-CR-04-048","pages":%d}' % pages)
    print("R07-CR-04-048", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-04-048 台架/跟踪检查：存储路线第 3 站 SD/eMMC / 坏块与磨损实验
# 期望：8 GB、4-bit、50 MHz、20 MB/s、块 512 B；验收评分表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 接线错误，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-04-048 batch=CR-04 topic=sdcard pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障 R07-CR-04-048：存储路线第 3 站 SD/eMMC 的 坏块与磨损实验 出现 验收未通过，复现条件 8 GB、4-bit、50 MHz、20 MB/s、块 512 B；保存 接线检查表 状态与 实验板 SCK 波形后排除外围，确认 填写验收复盘表 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CR-04-048）

> 以下链接把 R07-CR-04-048 中的 存储路线第 3 站 SD/eMMC 与 坏块与磨损实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双 Bank 启动 BOOT 引脚冲突：存储测试点与仪器探头（校验）](/docs/hardware/r07-hw10-storage-fault-cases/039-ota-12-16-storage-testpoint-probe)（硬件开发 · HW-10）
- [MCUboot A/B 槽与 swap 升级：分区表与 NVS/配置存储（清单）](/docs/software/r07-sw05-ota-firmware-update/126-ota-05-06-partition-nvs)（软件编程 · SW-05）
- [ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch02-esp-storage/042-ota-06-09-mcuboot-rollback-map)（芯片专栏 · CH-02）

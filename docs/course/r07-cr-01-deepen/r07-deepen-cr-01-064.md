---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/168-shenhua-obj07-asp34.md
deepened_in: 第2层R07
description: l4 外设存储专题的中英术语与手册阅读：面向 CR-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-064）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- topic/performance
- performance
- platform/course
- extra_deepen
title: 深化：l4 外设存储专题：中英术语与手册阅读（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l4 外设存储专题：中英术语与手册阅读（坏块）

> 范围声明：R07-CR-01-064 只覆盖 l4 外设存储专题 的 中英术语与手册阅读，寄存器、引脚与存储参数按 存储课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

R07-CR-01-064 索引：bilingual-datasheet-terms；中英术语与手册阅读；坏块；l4 外设存储专题；实验记录表；故障复盘表；创建第一个 Flash 读写实验；填写验收复盘表；实验板 CS；掉电测试触发；挂载失败告警；bfae945cdbf7；校验 7e8fe80fe9f66247d9f08b6f；指纹 57c7d0d6a957cbaa36c0df7e。 0x7e8fe80fe9f66247d9f08b6f 0x57c7d0d6a957cbaa36c0df7e 0xbfae945cdbf7 0x7e8fe80fe9f6bfae94。

## 知识点 1：l4 外设存储专题：坏块场景下的中英术语与手册阅读结论（R07-CR-01-064）

R07-CR-01-064 处理 l4 外设存储专题 的 中英术语与手册阅读 时，先固定 实验板 CS 电平与 实验记录表 复位值，与 挂载失败告警 的恢复路径一并检查。对 l4 外设存储专题 的 中英术语与手册阅读，R07-CR-01-064，以 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CR-01-064；对象：l4 外设存储专题（CR-01 / SD/eMMC 卡与块存储）。
- 关键约束：SPI/I2C 总线、DMA 搬运、SDIO 4-bit、卡检测中断，逻辑分析仪解码命令，验收 1 MB/s 读 SD。
- 目标模式：坏块；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、实验记录表 读回与 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 同时成立（R07-CR-01-064）。

- R07-CR-01-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l4 外设存储专题（CR-01）：SPI/I2C 总线、DMA 搬运、SDIO 4-bit、卡检测中断，逻辑分析仪解码命令，验收 1 MB/s 读 SD |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 1 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | 实验记录表 与 故障复盘表；接口调用 创建第一个 Flash 读写实验 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 CS；中断/事件 掉电测试触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 1 MB/s 效率 4%；512 B 块读 512.00 µs；容量 4 GB |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-064 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：l4 外设存储专题的中英术语与手册阅读边界与恢复（R07-CR-01-064）

若 l4 外设存储专题 的 中英术语与手册阅读 触发 HardFault，R07-CR-01-064 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R07-CR-01-064 中，l4 外设存储专题 的 中英术语与手册阅读，对比正常与失败现场的 实验记录表 读回，修复后追加一条回归测试。

- R07-CR-01-064 的故障与错误索引：

| 症状/错误线索（R07-CR-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 故障复盘表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 CS 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-064 的边界测试覆盖 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-064）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：从实验记录表到创建第一个 Flash 读写实验：l4 外设存储专题配置（R07-CR-01-064）

R07-CR-01-064 面向 l4 外设存储专题 的 中英术语与手册阅读，按 坏块 模式组织配置与校验步骤，完成后用 验收未通过 注入边界测试。R07-CR-01-064 处理 l4 外设存储专题 的 中英术语与手册阅读 时，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CR-01-064）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-064 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、故障复盘表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 填写验收复盘表 输出，按 R07-CR-01-064 记录 4 GB、4-bit、50 MHz、1 MB/s、块 512 B。
5. 注入 挂载失败告警 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-064）。

- 主代码示例（R07-CR-01-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-01-064 | l4 外设存储专题 | 中英术语与手册阅读 | 4 GB、4-bit、50 MHz、1 MB/s、块 512 B（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 4194304
PAGE_B = 512
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=故障复盘表 pin=实验板 CS irq=掉电测试触发；创建第一个 Flash 读写实验 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 4 GB、4-bit、50 MHz、1 MB/s、块 512 B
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
    atomic_write("r07-R07-CR-01-064.json", b'{"cid":"R07-CR-01-064","pages":%d}' % pages)
    print("R07-CR-01-064", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-064 台架/跟踪检查：l4 外设存储专题 / 中英术语与手册阅读
# 期望：4 GB、4-bit、50 MHz、1 MB/s、块 512 B；实验记录表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、挂载失败告警 与 验收未通过，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 1 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CR-01-064 batch=CR-01 topic=sdcard pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 调试 R07-CR-01-064：l4 外设存储专题 在 坏块 模式出现 验收未通过；核对供电、时钟与 实验板 CS 电平，读回 实验记录表/故障复盘表 发现 创建第一个 Flash 读写实验 配置与预期不符，改为 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 后通过。

## 知识点 4：l4 外设存储专题的坏块版本差异与兼容（R07-CR-01-064）

从维护角度，R07-CR-01-064 建议把 l4 外设存储专题 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R07-CR-01-064）：l4 外设存储专题 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CR-01-064 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 4 GB、4-bit、50 MHz、1 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、掉电测试触发 与 填写验收复盘表 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-064 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-01-064）：核对 实验板 CS 复用、实验记录表/故障复盘表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：l4 外设存储专题的中英术语与手册阅读（R07-CR-01-064）

验收 l4 外设存储专题 时，R07-CR-01-064 至少检查 实验板 CS 波形、实验记录表 读回、掉电测试触发 计数、文件系统状态与日志五类证据。量产前复核 l4 外设存储专题，R07-CR-01-064 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CR-01-064 交付前逐项勾选：
- [ ] 确认 l4 外设存储专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-064 已归档。
- [ ] 核对 R07-CR-01-064 的 实验板 CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 故障复盘表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-064 的 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、1 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-064）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l4 外设存储专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：l4 外设存储专题的中英术语与手册阅读（R07-CR-01-064）

若把 l4 外设存储专题 的 中英术语与手册阅读 写成初始化序列，R07-CR-01-064 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。就 l4 外设存储专题 的 中英术语与手册阅读 而言，R07-CR-01-064，用 实验板 CS 电平变化解释 掉电测试触发 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-01-064）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-01-064）：l4 外设存储专题 须同时核对 实验板 CS、实验记录表 与 故障复盘表 的读回条件。
- 公式展开（R07-CR-01-064）：4-bit@50 MHz 理论=25.0 MB/s，实测 1 MB/s 效率 4%；512 B 块读 512.00 µs；容量 4 GB。

- R07-CR-01-064 的公式口径按 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-01-064 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-064） | 存储课程路线（实验与验收记录） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 1 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 l4 外设存储专题 数据手册为准 |

- R07-CR-01-064 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-064） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 1 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：l4 外设存储专题的中英术语与手册阅读数据表与误差（R07-CR-01-064）

就 l4 外设存储专题 的 中英术语与手册阅读 而言，R07-CR-01-064，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。R07-CR-01-064 面向 l4 外设存储专题 的 中英术语与手册阅读，同时记录 实验板 CS 波形与 实验记录表 读回，测量时长不少于 30 min。

- R07-CR-01-064 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CR-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，1 MB/s | 512 B 块读 512.00 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | 挂载失败告警 | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CR-01-064 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、1 MB/s、块 512 B 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 故障复盘表。

## 交叉链接（R07-CR-01-064）

> 以下链接把 R07-CR-01-064 中的 l4 外设存储专题 与 中英术语与手册阅读 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：存储接口引脚与供电（加密）](/docs/hardware/r07-hw02-flash-basics/175-spi-flash-15-01-storage-pin-power)（硬件开发 · HW-02）
- [深化：断电一致性测试矩阵：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-034)（软件编程 · SW-06）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
- 原页互链：[深化：l6 系统阶段：可观测验收标准（验收）](/docs/course/cr-01-deepen/168-shenhua-obj07-asp34)（同栏目基础页，R07 独立深化对应原页）

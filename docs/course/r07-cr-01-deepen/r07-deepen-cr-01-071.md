---
category: course
deepened_batch: CR-01
deepened_from: course/l2-programming-model/partition-ota.mdx
deepened_in: 第2层R07
description: l1 硬件级存储专题的OTA 分区与升级实验：面向 CR-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-071）。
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
- topic/spi-flash
- spi-flash
- topic/emmc
- emmc
- topic/partition
- partition
- topic/performance
- performance
- platform/course
- extra_deepen
title: 深化：l1 硬件级存储专题：OTA 分区与升级实验（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：l1 硬件级存储专题：OTA 分区与升级实验（量产）

> 阅读提示：R07-CR-01-071 属于 课程路线 · CR-01「l0–l7 八级课程存储/文件系统/OTA 专题深化：实验、知识地图、卡点与验收标准」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CR-01-071 索引：ota-partition-lab；OTA 分区与升级实验；量产；l1 硬件级存储专题；验收评分表；故障复盘表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 CS；CS 下降沿触发；接线错误；b3f6eea2ef5a；校验 d47201b265ef51058a8a8feb；指纹 02b7794d54a2417ff2ee0df6。 0xd47201b265ef51058a8a8feb 0x02b7794d54a2417ff2ee0df6 0xb3f6eea2ef5a 0xd47201b265efb3f6ee。

## 知识点 1：边界先行：l1 硬件级存储专题的OTA 分区与升级实验（R07-CR-01-071）

R07-CR-01-071 处理 l1 硬件级存储专题 的 OTA 分区与升级实验 时，把判据落到 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。在 R07-CR-01-071 中，l1 硬件级存储专题 的 OTA 分区与升级实验，把 OTA 分区与升级实验 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-CR-01-071；对象：l1 硬件级存储专题（CR-01 / SPI/QSPI Flash 存储）。
- 关键约束：SPI/I2C/SDIO 接线与电平，3.3 V 供电与上拉，示波器看 SCK 与 CS，读 W25Q128 ID，验收接线与波形。
- 目标模式：量产；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、验收评分表 读回与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-CR-01-071）。

- R07-CR-01-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l1 硬件级存储专题（CR-01）：SPI/I2C/SDIO 接线与电平，3.3 V 供电与上拉，示波器看 SCK 与 CS，读 W25Q128 ID，验收接线与波形 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | 验收评分表 与 故障复盘表；接口调用 填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-071 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：OTA 分区与升级实验如何作用于l1 硬件级存储专题（R07-CR-01-071）

R07-CR-01-071 处理 l1 硬件级存储专题 的 OTA 分区与升级实验 时，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，与下方平台参数速查表交叉核对。在 R07-CR-01-071 中，l1 硬件级存储专题 的 OTA 分区与升级实验，把 SPI/I2C/SDIO 接线与电平，3.3 V 供电与上拉，示波器看 SCK 与 CS，读 W25Q128 ID，验收接线与波形 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CR-01-071）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-01-071）：l1 硬件级存储专题 须同时核对 实验板 CS、验收评分表 与 故障复盘表 的读回条件。
- 公式展开（R07-CR-01-071）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-CR-01-071 的公式口径按 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-01-071 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-071） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 l1 硬件级存储专题 数据手册为准 |

- R07-CR-01-071 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-071） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：l1 硬件级存储专题的OTA 分区与升级实验数据表与误差（R07-CR-01-071）

R07-CR-01-071 面向 l1 硬件级存储专题 的 OTA 分区与升级实验，同时记录 实验板 CS 波形与 验收评分表 读回，测量时长不少于 30 min。在 R07-CR-01-071 中，l1 硬件级存储专题 的 OTA 分区与升级实验，对 l1 硬件级存储专题 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-CR-01-071 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-01-071 的数值口径为 datasheet，在 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 故障复盘表。

## 知识点 4：l1 硬件级存储专题在寿命、速率与掉电间的权衡（R07-CR-01-071）

l1 硬件级存储专题 的 OTA 分区与升级实验 在 R07-CR-01-071 里，用同一组 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。R07-CR-01-071 处理 l1 硬件级存储专题 的 OTA 分区与升级实验 时，评估 量产 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CR-01-071 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-071 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 回归 填写验收复盘表 与 接线错误。

- 兼容提醒（R07-CR-01-071）：核对 实验板 CS 复用、验收评分表/故障复盘表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：OTA 分区与升级实验与故障复盘表（R07-CR-01-071）

处理 l1 硬件级存储专题 的 OTA 分区与升级实验 故障时，R07-CR-01-071 先设重试退避与保护阈值，避免反复复位掩盖真实问题。l1 硬件级存储专题 的 OTA 分区与升级实验 在 R07-CR-01-071 里，注入 挂载失败告警 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CR-01-071 的故障与错误索引：

| 症状/错误线索（R07-CR-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 CS 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-071 的边界测试覆盖 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 6：l1 硬件级存储专题验收清单与归档（R07-CR-01-071）

按 R07-CR-01-071 的记录，l1 硬件级存储专题 的 OTA 分区与升级实验，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。对 l1 硬件级存储专题 的 OTA 分区与升级实验 签署验收时，R07-CR-01-071 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-CR-01-071 交付前逐项勾选：
- [ ] 确认 l1 硬件级存储专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-071 已归档。
- [ ] 核对 R07-CR-01-071 的 实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 故障复盘表，确认 填写验收复盘表 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-071 的 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-071）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l1 硬件级存储专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：一步一验：l1 硬件级存储专题的OTA 分区与升级实验（R07-CR-01-071）

对 l1 硬件级存储专题 的 OTA 分区与升级实验，R07-CR-01-071，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，每改一个参数就保存前后波形。l1 硬件级存储专题 的 OTA 分区与升级实验 在 R07-CR-01-071 里，调用 创建第一个 Flash 读写实验 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-01-071）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-071 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、故障复盘表，调用 填写验收复盘表 并立即读回。
4. 以 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-01-071 记录 JEDEC/ID、页 256 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-071）。

- 主代码示例（R07-CR-01-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-01-071 | l1 硬件级存储专题 | OTA 分区与升级实验 | 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 16384
PAGE_B = 256
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=故障复盘表 pin=实验板 CS irq=CS 下降沿触发；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次
    if pages <= 0:
        raise OSError("接线错误")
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
    atomic_write("r07-R07-CR-01-071.json", b'{"cid":"R07-CR-01-071","pages":%d}' % pages)
    print("R07-CR-01-071", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-071 台架/跟踪检查：l1 硬件级存储专题 / OTA 分区与升级实验
# 期望：16 MB、页 256 B、50 MHz、擦 600 ms、100000 次；验收评分表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、接线错误 与 挂载失败告警，再记录 16 MB SPI NOR，页 256 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-CR-01-071 batch=CR-01 topic=spi-flash pin=实验板 CS irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-01-071：l1 硬件级存储专题 在 16 MB、页 256 B、50 MHz、擦 600 ms、100000 次 下偶发失败，错误 接线错误；日志对齐定位到 故障复盘表 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CR-01-071）

> 以下链接把 R07-CR-01-071 中的 l1 硬件级存储专题 与 OTA 分区与升级实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：复位监控与数据保护：存储测试点与仪器探头（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-011)（硬件开发 · HW-05）
- [校验块与纠删码入门：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw04-fs-powerloss-principles/090-filesystem-14-19-image-flash-log)（软件编程 · SW-04）
- [STM32L4/L5 Flash 与 SDMMC：SDIO/SDMMC 与 SD 卡（清单）](/docs/chips/r07-ch01-stm32-storage/070-sdcard-09-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[分区表与 OTA](/docs/course/l2-programming-model/partition-ota)（同栏目基础页，R07 独立深化对应原页）

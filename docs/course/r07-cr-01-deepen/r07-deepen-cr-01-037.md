---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/018-shenhua-obj04-asp04.md
deepened_in: 第2层R07
description: l5 无线 OTA 专题的坏块与磨损实验：面向 CR-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-037）。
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
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/wear
- wear
- topic/resume
- resume
- platform/course
- extra_deepen
title: 深化：l5 无线 OTA 专题：坏块与磨损实验（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l5 无线 OTA 专题：坏块与磨损实验（双分区）

> 本页要点（R07-CR-01-037）：l5 无线 OTA 专题 在 双分区 场景下执行 坏块与磨损实验，核心判据是 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

R07-CR-01-037 索引：badblock-wear-lab；坏块与磨损实验；双分区；l5 无线 OTA 专题；验收评分表；接线检查表；填写验收复盘表；创建第一个 Flash 读写实验；实验板 MISO；实验 tick 中断；接线错误；79b5a8a0b8da；校验 de74d290c50874a95ff36439；指纹 889862eef6141ae1dcf082f8。 0xde74d290c50874a95ff36439 0x889862eef6141ae1dcf082f8 0x79b5a8a0b8da 0xde74d290c50879b5a8。

## 知识点 1：R07-CR-01-037：l5 无线 OTA 专题与坏块与磨损实验的边界

开始 l5 无线 OTA 专题 的 坏块与磨损实验 之前，R07-CR-01-037 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。对 l5 无线 OTA 专题 做 坏块与磨损实验 时，R07-CR-01-037 要求记录对象型号、验收评分表 复位值、实验板 MISO 外围电路与 双分区 条件。

- 记录号：R07-CR-01-037；对象：l5 无线 OTA 专题（CR-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32 Wi-Fi HTTP OTA 1.5 MB 包升级 30 s，MQTT 通知升级，断网重试 3 次，验收升级与回滚。
- 目标模式：双分区；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-01-037）。

- R07-CR-01-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线 OTA 专题（CR-01）：ESP32 Wi-Fi HTTP OTA 1.5 MB 包升级 30 s，MQTT 通知升级，断网重试 3 次，验收升级与回滚 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 填写验收复盘表 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-037 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从验收评分表看l5 无线 OTA 专题的坏块与磨损实验（R07-CR-01-037）

R07-CR-01-037 处理 l5 无线 OTA 专题 的 坏块与磨损实验 时，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，再谈上层文件系统或升级策略。R07-CR-01-037 面向 l5 无线 OTA 专题 的 坏块与磨损实验，把 填写验收复盘表 与 创建第一个 Flash 读写实验 的调用顺序画成时序，确认 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CR-01-037）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-01-037）：l5 无线 OTA 专题 须同时核对 实验板 MISO、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-01-037）：镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CR-01-037 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-01-037 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-037） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 l5 无线 OTA 专题 数据手册为准 |

- R07-CR-01-037 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-037） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：l5 无线 OTA 专题的双分区台架与判据（R07-CR-01-037）

就 l5 无线 OTA 专题 的 坏块与磨损实验 而言，R07-CR-01-037，用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 采样 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。对 l5 无线 OTA 专题 的 坏块与磨损实验，R07-CR-01-037，同时记录 实验板 MISO 波形与 验收评分表 读回，不把计算值冒充实测波形。

- R07-CR-01-037 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.05 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-01-037 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 接线检查表。

## 知识点 4：坏块与磨损实验选型：l5 无线 OTA 专题的替代与边界（R07-CR-01-037）

在 R07-CR-01-037 中，l5 无线 OTA 专题 的 坏块与磨损实验，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-CR-01-037 的 API 对照中，l5 无线 OTA 专题 的 填写验收复盘表 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CR-01-037 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、实验 tick 中断 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-037 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 填写验收复盘表 与 接线错误。

- 兼容提醒（R07-CR-01-037）：核对 实验板 MISO 复用、验收评分表/接线检查表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：l5 无线 OTA 专题的坏块与磨损实验边界与恢复（R07-CR-01-037）

对 l5 无线 OTA 专题 的 坏块与磨损实验，R07-CR-01-037，按供电、引脚、寄存器、事件逐层排除，确认 实验 tick 中断 计数与事件数一致。对 l5 无线 OTA 专题 的 坏块与磨损实验，R07-CR-01-037，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CR-01-037 的故障与错误索引：

| 症状/错误线索（R07-CR-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 接线检查表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-037 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 6：l5 无线 OTA 专题验收清单与归档（R07-CR-01-037）

就 l5 无线 OTA 专题 的 坏块与磨损实验 而言，R07-CR-01-037，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。l5 无线 OTA 专题 的 坏块与磨损实验 在 R07-CR-01-037 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-CR-01-037 交付前逐项勾选：
- [ ] 确认 l5 无线 OTA 专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-037 已归档。
- [ ] 核对 R07-CR-01-037 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 填写验收复盘表 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-037 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-037）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l5 无线 OTA 专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：l5 无线 OTA 专题接线、配置与代码（R07-CR-01-037）

R07-CR-01-037 提供的命令仅用于教学台架，运行前核对 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 版本、目标型号与接线图，避免地址或分区误用。复现 l5 无线 OTA 专题 的 坏块与磨损实验 时，R07-CR-01-037 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-CR-01-037）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-037 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、接线检查表，调用 填写验收复盘表 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-01-037 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-037）。

- 主代码示例（R07-CR-01-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-01-037 | l5 无线 OTA 专题 | 坏块与磨损实验 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 1536
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 MISO irq=实验 tick 中断；填写验收复盘表 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-01-037.json", b'{"cid":"R07-CR-01-037","pages":%d}' % pages)
    print("R07-CR-01-037", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-037 台架/跟踪检查：l5 无线 OTA 专题 / 坏块与磨损实验
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 挂载失败告警，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-01-037 batch=CR-01 topic=ota pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-01-037：l5 无线 OTA 专题 在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 接线错误；日志对齐定位到 接线检查表 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CR-01-037）

> 以下链接把 R07-CR-01-037 中的 l5 无线 OTA 专题 与 坏块与磨损实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡检测与写保护开关：卡检测/写保护/热插拔 ESD（压测）](/docs/hardware/r07-hw04-sd-emmc-hardware/168-sdcard-06-08-cd-wp-esd)（硬件开发 · HW-04）
- [深化：磨损均衡动态与静态：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-021)（软件编程 · SW-03）
- [nRF52840 FDS 与 Settings：时钟/供电与 Flash 写功耗（坏块）](/docs/chips/r07-ch04-nrf-storage/011-eeprom-02-17-clock-power-flash-write)（芯片专栏 · CH-04）
- 原页互链：[深化：l3 Arduino 阶段：知识地图与结构关系（验收）](/docs/course/cr-01-deepen/018-shenhua-obj04-asp04)（同栏目基础页，R07 独立深化对应原页）

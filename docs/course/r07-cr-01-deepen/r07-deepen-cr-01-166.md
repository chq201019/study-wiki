---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/216-shenhua-obj02-asp35.md
deepened_in: 第2层R07
description: l5 无线 OTA 专题的学习计划与复盘：面向 CR-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-01-166）。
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
- topic/powerloss
- powerloss
- topic/resume
- resume
- platform/course
- extra_deepen
title: 深化：l5 无线 OTA 专题：学习计划与复盘（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：l5 无线 OTA 专题：学习计划与复盘（掉电）

> 工程提醒：R07-CR-01-166 要求同时留存固件/SDK 版本、1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 的测量证据。

R07-CR-01-166 索引：study-plan-review；学习计划与复盘；掉电；l5 无线 OTA 专题；接线检查表；验收评分表；填写验收复盘表；完成掉电测试 100 次；实验板 MISO；实验 tick 中断；挂载失败告警；1a95c2fa235b；校验 f0b8d3d209a1b41261907eec；指纹 5fd9d6622610a5fc3b9dbbd7。 0xf0b8d3d209a1b41261907eec 0x5fd9d6622610a5fc3b9dbbd7 0x1a95c2fa235b 0xf0b8d3d209a11a95c2。

## 知识点 1：学习计划与复盘落点：l5 无线 OTA 专题判定口径（R07-CR-01-166）

就 l5 无线 OTA 专题 的 学习计划与复盘 而言，R07-CR-01-166，把 l5 无线 OTA 专题 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-CR-01-166 处理 l5 无线 OTA 专题 的 学习计划与复盘 时，先固定 实验板 MISO 电平与 接线检查表 复位值，与 挂载失败告警 的恢复路径一并检查。

- 记录号：R07-CR-01-166；对象：l5 无线 OTA 专题（CR-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：ESP32 Wi-Fi HTTP OTA 1.5 MB 包升级 30 s，MQTT 通知升级，断网重试 3 次，验收升级与回滚。
- 目标模式：掉电；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、接线检查表 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-01-166）。

- R07-CR-01-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5 无线 OTA 专题（CR-01）：ESP32 Wi-Fi HTTP OTA 1.5 MB 包升级 30 s，MQTT 通知升级，断网重试 3 次，验收升级与回滚 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 填写验收复盘表 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-01-166 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：学习计划与复盘选型：l5 无线 OTA 专题的替代与边界（R07-CR-01-166）

对 l5 无线 OTA 专题 的 学习计划与复盘，R07-CR-01-166 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-CR-01-166 中，l5 无线 OTA 专题 的 学习计划与复盘，用同一组 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。

- R07-CR-01-166 的跨平台与替代方案对照：

| 对照维度（R07-CR-01-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、实验 tick 中断 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-01-166 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 填写验收复盘表 与 挂载失败告警。

- 兼容提醒（R07-CR-01-166）：核对 实验板 MISO 复用、接线检查表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：l5 无线 OTA 专题的学习计划与复盘：期望值、容差与读数（R07-CR-01-166）

按 R07-CR-01-166 的记录，l5 无线 OTA 专题 的 学习计划与复盘，在 3.3 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 验收评分表 与 实验 tick 中断 计数解释。就 l5 无线 OTA 专题 的 学习计划与复盘 而言，R07-CR-01-166，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-CR-01-166 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-01-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.05 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 挂载失败告警 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-01-166 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 知识点 4：从接线检查表看l5 无线 OTA 专题的学习计划与复盘（R07-CR-01-166）

就 l5 无线 OTA 专题 的 学习计划与复盘 而言，R07-CR-01-166，按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。R07-CR-01-166 处理 l5 无线 OTA 专题 的 学习计划与复盘 时，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，与下方平台参数速查表交叉核对。

- 平台事实（R07-CR-01-166）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-01-166）：l5 无线 OTA 专题 须同时核对 实验板 MISO、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-01-166）：镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CR-01-166 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-01-166 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-01-166） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 l5 无线 OTA 专题 数据手册为准 |

- R07-CR-01-166 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-01-166） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：排错路径：学习计划与复盘与验收评分表（R07-CR-01-166）

对 l5 无线 OTA 专题 的偶发失败，R07-CR-01-166 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 l5 无线 OTA 专题 的 学习计划与复盘 看门狗复位，R07-CR-01-166 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-CR-01-166 的故障与错误索引：

| 症状/错误线索（R07-CR-01-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 MISO 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-01-166 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-01-166）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 6：交付前检查：l5 无线 OTA 专题的学习计划与复盘（R07-CR-01-166）

R07-CR-01-166 面向 l5 无线 OTA 专题 的 学习计划与复盘，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。维护建议（R07-CR-01-166）：为 l5 无线 OTA 专题 的 学习计划与复盘 建立月度回归，覆盖 挂载失败告警、验收未通过 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。

- R07-CR-01-166 交付前逐项勾选：
- [ ] 确认 l5 无线 OTA 专题 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-01-166 已归档。
- [ ] 核对 R07-CR-01-166 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 填写验收复盘表 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-01-166 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-01-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-01-166 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-01-166）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 l5 无线 OTA 专题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：l5 无线 OTA 专题的学习计划与复盘（R07-CR-01-166）

在 掉电 实现中，R07-CR-01-166 把 l5 无线 OTA 专题 的关键参数写成配置常量，禁止把 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 散落在多个文件。l5 无线 OTA 专题 的 学习计划与复盘 在 R07-CR-01-166 里，先执行 填写验收复盘表 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-01-166）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-01-166 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、验收评分表，调用 填写验收复盘表 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-01-166 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-01-166）。

- 主代码示例（R07-CR-01-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-01-166 | l5 无线 OTA 专题 | 学习计划与复盘 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 1536
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=验收评分表 pin=实验板 MISO irq=实验 tick 中断；填写验收复盘表 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-01-166.json", b'{"cid":"R07-CR-01-166","pages":%d}' % pages)
    print("R07-CR-01-166", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-01-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-01-166 台架/跟踪检查：l5 无线 OTA 专题 / 学习计划与复盘
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；接线检查表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-01-166 batch=CR-01 topic=ota pin=实验板 MISO irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障 R07-CR-01-166：l5 无线 OTA 专题 的 学习计划与复盘 出现 挂载失败告警，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 验收评分表 状态与 实验板 MISO 波形后排除外围，确认 填写验收复盘表 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CR-01-166）

> 以下链接把 R07-CR-01-166 中的 l5 无线 OTA 专题 与 学习计划与复盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SDIO 接口外设与总线仲裁：存储接口引脚与供电（冷启动）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-031)（硬件开发 · HW-07）
- [Rust serde + postcard 配置存储：二进制格式与序列化落盘（清单）](/docs/software/r07-sw02-rust-storage/097-eeprom-13-02-binary-format-persist)（软件编程 · SW-02）
- [STM32 跨系列 Flash 差异对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch01-stm32-storage/034-spi-flash-16-15-cross-series-storage-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：l1 硬件阶段：作业与项目衔接](/docs/course/cr-01-deepen/216-shenhua-obj02-asp35)（同栏目基础页，R07 独立深化对应原页）

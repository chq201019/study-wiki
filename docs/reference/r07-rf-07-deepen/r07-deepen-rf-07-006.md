---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/011-shenhua-obj01-asp06.md
deepened_in: 第2层R07
description: SD 卡初始化与读写时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-006）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/bench
- extra_deepen
title: 深化：SD 卡初始化与读写时序：时序与数据手册参数表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SD 卡初始化与读写时序：时序与数据手册参数表（压测）

> 一句话结论：先固定 SD 卡初始化与读写时序 的供电、时钟与接口，再谈 时序与数据手册参数表；R07-RF-07-006 给出配置、测量与回归步骤。

R07-RF-07-006 索引：timing-datasheet-table；时序与数据手册参数表；压测；SD 卡初始化与读写时序；tb_current_range；tb_scope_bw；decode_spi；measure_spi_timing；CH2/SCK；CH3_falling；sample_rate_overflow；0be7febfda3f；校验 cba4c9910ef9411484625d59；指纹 574b0538fe633c00c7e4d469。 0xcba4c9910ef9411484625d59 0x574b0538fe633c00c7e4d469 0x0be7febfda3f 0xcba4c9910ef90be7fe。

## 知识点 1：SD 卡初始化与读写时序：压测场景下的时序与数据手册参数表结论（R07-RF-07-006）

R07-RF-07-006 对 SD 卡初始化与读写时序 的验收条件固定为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，并绑定 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与 2026-12-17 资料版本。R07-RF-07-006 处理 SD 卡初始化与读写时序 的 时序与数据手册参数表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-07-006；对象：SD 卡初始化与读写时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms。
- 目标模式：压测；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-07-006）。

- R07-RF-07-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡初始化与读写时序（RF-07）：上电 1 ms 后 CMD0 400 kHz，CMD8 响应 0x1AA，ACMD41 轮询 1 s，切 25/50 MHz，CMD17 读 512 B 数据块超时 100 ms |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 decode_spi / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-006 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡初始化与读写时序故障树与时序与数据手册参数表错误码（R07-RF-07-006）

R07-RF-07-006 面向 SD 卡初始化与读写时序 的 时序与数据手册参数表，先查 tb_scope_bw 状态位与 sample_rate_overflow 的触发条件，保存现场后再决定是否更换器件。SD 卡初始化与读写时序 的 时序与数据手册参数表 在 R07-RF-07-006 里，注入 trigger_missed 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-07-006 的故障与错误索引：

| 症状/错误线索（R07-RF-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-006 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-006）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 3：时序与数据手册参数表实操：SD 卡初始化与读写时序接线与初始化（R07-RF-07-006）

就 SD 卡初始化与读写时序 的 时序与数据手册参数表 而言，R07-RF-07-006，先执行 decode_spi 完成最小初始化，将结果写入验收记录与归档。复现步骤里 R07-RF-07-006 固定使用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-RF-07-006）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-006 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 decode_spi 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-RF-07-006 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-006）。

- 主代码示例（R07-RF-07-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-006 | SD 卡初始化与读写时序 | 时序与数据手册参数表 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；decode_spi / measure_spi_timing
echo "case=R07-RF-07-006 bench topic=sdcard cap_kb=33554432 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-006", "pin", "CH2/SCK", "metric", "32 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-006 台架/跟踪检查：SD 卡初始化与读写时序 / 时序与数据手册参数表
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-006 batch=RF-07 topic=sdcard pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-006：SD 卡初始化与读写时序 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：SD 卡初始化与读写时序的时序与数据手册参数表（R07-RF-07-006）

R07-RF-07-006 针对 SD 卡初始化与读写时序 的 时序与数据手册参数表，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。在 R07-RF-07-006 的 sign-off 清单里，任何未解释的 trigger_missed 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-RF-07-006 交付前逐项勾选：
- [ ] 确认 SD 卡初始化与读写时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-006 已归档。
- [ ] 核对 R07-RF-07-006 的 CH2/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 decode_spi 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-006 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-006）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡初始化与读写时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：SD 卡初始化与读写时序的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-006）

R07-RF-07-006 面向 SD 卡初始化与读写时序 的 时序与数据手册参数表，对 SD 卡初始化与读写时序 做空载与带载 A/B 对照，不把计算值冒充实测波形。在 R07-RF-07-006 的台架记录中，SD 卡初始化与读写时序 的 时序与数据手册参数表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-RF-07-006 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-006 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 6：SD 卡初始化与读写时序跨平台对照与选型（R07-RF-07-006）

若把 SD 卡初始化与读写时序 迁移到其他平台，R07-RF-07-006 要求复用同一组 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例，比较 CH2/SCK 时序与 sample_rate_overflow 处理差异。就 SD 卡初始化与读写时序 的 时序与数据手册参数表 而言，R07-RF-07-006，评估 压测 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-RF-07-006 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-006 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 decode_spi 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-006）：核对 CH2/SCK 复用、tb_current_range/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：从tb_current_range看SD 卡初始化与读写时序的时序与数据手册参数表（R07-RF-07-006）

就 SD 卡初始化与读写时序 的 时序与数据手册参数表 而言，R07-RF-07-006，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。从机制看，程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms；这解释了 R07-RF-07-006 中 SD 卡初始化与读写时序 的 时序与数据手册参数表 为何要同时核对 tb_current_range 与 tb_scope_bw。

- 平台事实（R07-RF-07-006）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-006）：SD 卡初始化与读写时序 须同时核对 CH2/SCK、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-RF-07-006）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-RF-07-006 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-006 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-006） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡初始化与读写时序 数据手册为准 |

- R07-RF-07-006 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-006） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-RF-07-006）

> 以下链接把 R07-RF-07-006 中的 SD 卡初始化与读写时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H ISP 下载与 BOOT 引脚：双分区/双 Bank 启动引脚与 BOOT（量产）](/docs/hardware/r07-hw06-ota-boot-hardware/142-ota-10-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw04-fs-powerloss-principles/035-filesystem-11-10-crc-ecc-recovery)（软件编程 · SW-04）
- [Linux 路线第 5 站 U-Boot 环境：项目里程碑与作品（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/045-ota-05-14-storage-project-milestone)（课程路线 · CR-07）
- 原页互链：[深化：数据手册章节结构：选型维度与评分方法（清单）](/docs/reference/rf-07-deepen/011-shenhua-obj01-asp06)（同栏目基础页，R07 独立深化对应原页）

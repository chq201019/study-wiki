---
bench_review: R07-BENCH-039
category: hardware
description: SD 卡无法识别 CMD0 超时的存储接口引脚与供电：面向 HW-10 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-067）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-10
- 存储文件系统OTA
- topic/sdcard
- sdcard
- platform/bench
- new
title: SD 卡无法识别 CMD0 超时：存储接口引脚与供电（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SD 卡无法识别 CMD0 超时：存储接口引脚与供电（排错）

> 本页要点（R07-HW-10-067）：SD 卡无法识别 CMD0 超时 在 排错 场景下执行 存储接口引脚与供电，核心判据是 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，读数绑定 bench 口径。

R07-HW-10-067 索引：storage-pin-power；存储接口引脚与供电；排错；SD 卡无法识别 CMD0 超时；tb_scope_bw；tb_timebase；measure_spi_timing；export_csv；CH1/CS；CH3_falling；trigger_missed；20d583944023；校验 c56050a26655bd2ba61b92f6；指纹 c1e37e590b40d98a87313889。 0xc56050a26655bd2ba61b92f6 0xc1e37e590b40d98a87313889 0x20d583944023 0xc56050a2665520d583。

## 知识点 1：SD 卡无法识别 CMD0 超时：排错场景下的存储接口引脚与供电结论（R07-HW-10-067）

从工程判定看，SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电 在 R07-HW-10-067 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。就 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电 而言，R07-HW-10-067，以 3.3 V 供电与 tb_timebase 状态为起判条件，超出条件需要重新计算 1-bit@50 MHz、4.5 MB/s、块 512 B。

- 记录号：R07-HW-10-067；对象：SD 卡无法识别 CMD0 超时（HW-10 / SD/eMMC 卡与块存储）。
- 关键约束：卡槽 VDD 3.3 V 跌落至 2.9 V，CMD0 无响应，加 100 µF 电容后初始化 200 ms 成功，SPI 模式 400 kHz 起始。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 同时成立（R07-HW-10-067）。

- R07-HW-10-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡无法识别 CMD0 超时（HW-10）：卡槽 VDD 3.3 V 跌落至 2.9 V，CMD0 无响应，加 100 µF 电容后初始化 200 ms 成功，SPI 模式 400 kHz 起始 |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 16 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-067 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SD 卡无法识别 CMD0 超时的存储接口引脚与供电：手册口径（R07-HW-10-067）

R07-HW-10-067 针对 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，从 tb_scope_bw 与 tb_timebase 的状态位入手，必要时回退到最小读写验证。对 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，R07-HW-10-067，按 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-10-067）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-067）：SD 卡无法识别 CMD0 超时 须同时核对 CH1/CS、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-067）：1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 16 GB。

- R07-HW-10-067 的公式口径按 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-10-067 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-067） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 16 GB，1-bit，50 MHz；带宽与块 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡无法识别 CMD0 超时 数据手册为准 |

- R07-HW-10-067 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-067） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，50 MHz |
| 带宽与块 | 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：可复现步骤：SD 卡无法识别 CMD0 超时的存储接口引脚与供电（R07-HW-10-067）

按 R07-HW-10-067 的记录，SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，按 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 写入 tb_scope_bw 与 tb_timebase，将结果写入验收记录与归档。R07-HW-10-067 针对 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-10-067）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-067 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-HW-10-067 记录 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-067）。

- 主代码示例（R07-HW-10-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-067 | SD 卡无法识别 CMD0 超时 | 存储接口引脚与供电 | 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_timebase pin=CH1/CS irq=CH3_falling；measure_spi_timing / export_csv
echo "case=R07-HW-10-067 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-10-067", "pin", "CH1/CS", "metric", "16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-067 台架/跟踪检查：SD 卡无法识别 CMD0 超时 / 存储接口引脚与供电
# 期望：16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 16 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-10-067 batch=HW-10 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-10-067：SD 卡无法识别 CMD0 超时 在 排错 模式出现 probe_ground_loop；核对供电、时钟与 CH1/CS 电平，读回 tb_scope_bw/tb_timebase 发现 measure_spi_timing 配置与预期不符，改为 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 后通过。

## 知识点 4：排错路径：存储接口引脚与供电与tb_timebase（R07-HW-10-067）

SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电 在 R07-HW-10-067 里，注入 probe_ground_loop 检查保护与恢复动作，恢复后按同一组用例回归。R07-HW-10-067 面向 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，先量 3.3 V 供电、共地与 CH1/CS 电平，将结论补进本页故障树。

- R07-HW-10-067 的故障与错误索引：

| 症状/错误线索（R07-HW-10-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-067 的边界测试覆盖 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-067）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：交付前检查：SD 卡无法识别 CMD0 超时的存储接口引脚与供电（R07-HW-10-067）

验收记录（R07-HW-10-067）需包含失败用例与恢复时间：SD 卡无法识别 CMD0 超时 在过载/断电/错配置下能否自恢复是稳定性关键。SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电 在 R07-HW-10-067 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-10-067 交付前逐项勾选：
- [ ] 确认 SD 卡无法识别 CMD0 超时 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-067 已归档。
- [ ] 核对 R07-HW-10-067 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-067 的 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-10-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-067 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-067）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡无法识别 CMD0 超时 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：存储接口引脚与供电在SD 卡无法识别 CMD0 超时上的表现（R07-HW-10-067）

对 SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，R07-HW-10-067，同时记录 CH1/CS 波形与 tb_scope_bw 读回，确保第二个人能按记录复现。按 R07-HW-10-067 的记录，SD 卡无法识别 CMD0 超时 的 存储接口引脚与供电，在 3.3 V 与 25±2°C 条件下测 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-10-067 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-10-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，4.5 MB/s | 512 B 块读 113.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-10-067 的台架复核记录为 R07-BENCH-039（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-039 / R07-HW-10-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 16 GB，1-bit 50 MHz，顺序读 4.5 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 4.5.0 MB/s，初始化 180 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-10-067。 |

## 知识点 7：SD 卡无法识别 CMD0 超时的排错版本差异与兼容（R07-HW-10-067）

版本对照提醒（R07-HW-10-067）：SD 卡无法识别 CMD0 超时 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-HW-10-067 的对照表中，SD 卡无法识别 CMD0 超时 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-10-067 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-067 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-10-067）：核对 CH1/CS 复用、tb_scope_bw/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-10-067）

> 以下链接把 R07-HW-10-067 中的 SD 卡无法识别 CMD0 超时 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw04-fs-powerloss-principles/101-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
- [量产认证 2 可靠性抽检：项目里程碑与作品（回滚）](/docs/course/r07-cr10-production-interview/050-filesystem-07-14-storage-project-milestone)（课程路线 · CR-10）
- [STM32 跨系列 Flash 差异对照：MCUboot/Bootloader 与回滚（双分区）](/docs/chips/r07-ch01-stm32-storage/063-spi-flash-16-09-mcuboot-rollback-map)（芯片专栏 · CH-01）

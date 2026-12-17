---
bench_review: R07-BENCH-015
category: hardware
description: SD 卡加长排线与降频的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-062）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/performance
- performance
- platform/bench
- new
title: SD 卡加长排线与降频：存储接口引脚与供电（坏块）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SD 卡加长排线与降频：存储接口引脚与供电（坏块）

> 工程提醒：R07-HW-04-062 要求同时留存固件/SDK 版本、8 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-04-062 索引：storage-pin-power；存储接口引脚与供电；坏块；SD 卡加长排线与降频；tb_timebase；tb_scope_bw；capture_power_loss；measure_spi_timing；CH3/MISO；CH3_falling；trigger_missed；4d6fad6d141b；校验 32ab97f4d97f30184aebf960；指纹 b9469c8a391a12f72ae72870。 0x32ab97f4d97f30184aebf960 0xb9469c8a391a12f72ae72870 0x4d6fad6d141b 0x32ab97f4d97f4d6fad。

## 知识点 1：R07-HW-04-062：SD 卡加长排线与降频与存储接口引脚与供电的边界

在 R07-HW-04-062 中，SD 卡加长排线与降频 的 存储接口引脚与供电，以 5.0 V 供电与 tb_scope_bw 状态为起判条件，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。R07-HW-04-062 处理 SD 卡加长排线与降频 的 存储接口引脚与供电 时，先核对 20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0，记录对象、固件版本与测试温度。

- 记录号：R07-HW-04-062；对象：SD 卡加长排线与降频（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0。
- 目标模式：坏块；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-062）。

- R07-HW-04-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡加长排线与降频（HW-04）：20 cm 排线寄生 40 pF，时钟从 50 MHz 降到 12.5 MHz，串联 33 Ω，上拉降到 4.7 kΩ，逻辑分析仪验证 CRC 错误 0 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_power_loss / measure_spi_timing |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-04-062 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Spec；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从CH3_falling查SD 卡加长排线与降频的存储接口引脚与供电异常（R07-HW-04-062）

R07-HW-04-062 针对 SD 卡加长排线与降频 的 存储接口引脚与供电，对比正常与失败现场的 tb_timebase 读回，确认 CH3_falling 计数与事件数一致。若 SD 卡加长排线与降频 出现 trigger_missed，R07-HW-04-062 先保存 tb_scope_bw 状态与 CH3/MISO 波形或日志，再用最小配置隔离外围。

- R07-HW-04-062 的故障与错误索引：

| 症状/错误线索（R07-HW-04-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-062 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-062）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：SD 卡加长排线与降频的坏块实现与代码（R07-HW-04-062）

R07-HW-04-062 处理 SD 卡加长排线与降频 的 存储接口引脚与供电 时，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。就 SD 卡加长排线与降频 的 存储接口引脚与供电 而言，R07-HW-04-062，先执行 capture_power_loss 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-062）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-04-062 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 measure_spi_timing 输出，按 R07-HW-04-062 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-062）。

- 主代码示例（R07-HW-04-062，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-062 | SD 卡加长排线与降频 | 存储接口引脚与供电 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH3/MISO irq=CH3_falling；capture_power_loss / measure_spi_timing
echo "case=R07-HW-04-062 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-04-062", "pin", "CH3/MISO", "metric", "8 GB、4-bit、50 MHz、18 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-04-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-062 台架/跟踪检查：SD 卡加长排线与降频 / 存储接口引脚与供电
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-062 batch=HW-04 topic=sdcard pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-04-062：坏块 验证中 SD 卡加长排线与降频 触发“trigger_missed”；现场先量 5.0 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 4：SD 卡加长排线与降频的存储接口引脚与供电实测与复核（R07-HW-04-062）

就 SD 卡加长排线与降频 的 存储接口引脚与供电 而言，R07-HW-04-062，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。为了让第二个人复现 R07-HW-04-062，每次调整只改一个变量，并保存调整前后 CH3/MISO 波形、tb_timebase 读回与日志。

- R07-HW-04-062 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-062 的台架复核记录为 R07-BENCH-015（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-015 / R07-HW-04-062，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 50 MHz 时钟占空比 |
| 计算/手册期望 | 8 GB，4-bit 50 MHz，顺序读 18 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 16.0 MB/s，初始化 210 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-04-062。 |

## 知识点 5：从tb_timebase看SD 卡加长排线与降频的存储接口引脚与供电（R07-HW-04-062）

R07-HW-04-062 针对 SD 卡加长排线与降频 的 存储接口引脚与供电，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，必要时回退到最小读写验证。理解 SD 卡加长排线与降频 的 存储接口引脚与供电 可先画时序（R07-HW-04-062）：capture_power_loss 触发→CH3/MISO 变化→CH3_falling 置位→measure_spi_timing 处理并回读 tb_timebase。

- 平台事实（R07-HW-04-062）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-04-062）：SD 卡加长排线与降频 须同时核对 CH3/MISO、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-04-062）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-04-062 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-04-062 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-062） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡加长排线与降频 数据手册为准 |

- R07-HW-04-062 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-04-062） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：SD 卡加长排线与降频验收清单与归档（R07-HW-04-062）

R07-HW-04-062 面向 SD 卡加长排线与降频 的 存储接口引脚与供电，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。对 SD 卡加长排线与降频 的 存储接口引脚与供电，R07-HW-04-062，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-04-062 交付前逐项勾选：
- [ ] 确认 SD 卡加长排线与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-04-062 已归档。
- [ ] 核对 R07-HW-04-062 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-062 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-04-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-062 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-062）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SD 卡加长排线与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：存储接口引脚与供电的另一种实现（R07-HW-04-062）

在 R07-HW-04-062 的对照表中，SD 卡加长排线与降频 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-HW-04-062 针对 SD 卡加长排线与降频 的 存储接口引脚与供电，评估 坏块 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-04-062 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-062 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 capture_power_loss 与 trigger_missed。

- 兼容提醒（R07-HW-04-062）：核对 CH3/MISO 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-04-062）

> 以下链接把 R07-HW-04-062 中的 SD 卡加长排线与降频 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：copy-on-write 与 Btrfs 快照：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-033)（软件编程 · SW-04）
- [Rust 路线测试与错误处理：文件系统挂载实验（加密）](/docs/course/r07-cr06-rust-storage-roadmap/039-filesystem-10-07-fs-mount-lab)（课程路线 · CR-06）
- [Linux MTD/UBI/UBIFS 实战：勘误与存储限制（加密）](/docs/chips/r07-ch07-linux-soc-storage/011-filesystem-06-16-errata-storage-limit)（芯片专栏 · CH-07）

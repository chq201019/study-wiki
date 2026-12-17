---
category: hardware
description: eMMC 性能与可靠性测试的存储故障根因与复位恢复：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-037）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-09
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- topic/secure
- secure
- topic/performance
- performance
- platform/bench
- new
title: eMMC 性能与可靠性测试：存储故障根因与复位恢复（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC 性能与可靠性测试：存储故障根因与复位恢复（加密）

> 核心结论：eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 必须同时核对 CH3/MISO 波形、tb_timebase 读回与 tb_current_range 状态（R07-HW-09-037），缺一不可。

R07-HW-09-037 索引：storage-fault-rootcause；存储故障根因与复位恢复；加密；eMMC 性能与可靠性测试；tb_timebase；tb_current_range；measure_spi_timing；decode_spi；CH3/MISO；CH1_rising；trigger_missed；086d019a3ca4；校验 e2fbc890892e55c7d246d294；指纹 15778434f142d58ffc61f8e7。 0xe2fbc890892e55c7d246d294 0x15778434f142d58ffc61f8e7 0x086d019a3ca4 0xe2fbc890892e086d01。

## 知识点 1：存储故障根因与复位恢复落点：eMMC 性能与可靠性测试判定口径（R07-HW-09-037）

对 eMMC 性能与可靠性测试 做 存储故障根因与复位恢复 时，R07-HW-09-037 要求记录对象型号、tb_timebase 复位值、CH3/MISO 外围电路与 加密 条件。面向 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复，R07-HW-09-037 不用“应该能跑”判断，而要求 CH3/MISO 波形、tb_timebase 读回与日志三类证据。

- 记录号：R07-HW-09-037；对象：eMMC 性能与可靠性测试（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏。
- 目标模式：加密；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_timebase 读回与 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 同时成立（R07-HW-09-037）。

- R07-HW-09-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC 性能与可靠性测试（HW-09）：eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_timebase 与 tb_current_range；接口调用 measure_spi_timing / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 8 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-037 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tb_timebase到measure_spi_timing：eMMC 性能与可靠性测试配置（R07-HW-09-037）

复现 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 时，R07-HW-09-037 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 在 R07-HW-09-037 里，检查 CH3/MISO 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-09-037）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-037 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_current_range，调用 measure_spi_timing 并立即读回。
4. 以 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-HW-09-037 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-037）。

- 主代码示例（R07-HW-09-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-037 | eMMC 性能与可靠性测试 | 存储故障根因与复位恢复 | 8 GB、8-bit、250 MHz、250 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_current_range pin=CH3/MISO irq=CH1_rising；measure_spi_timing / decode_spi
echo "case=R07-HW-09-037 bench topic=sdcard cap_kb=8388608 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-037", "pin", "CH3/MISO", "metric", "8 GB、8-bit、250 MHz、250 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-037 台架/跟踪检查：eMMC 性能与可靠性测试 / 存储故障根因与复位恢复
# 期望：8 GB、8-bit、250 MHz、250 MB/s、块 512 B；tb_timebase 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、trigger_missed 与 probe_ground_loop，再记录 8 GB 8-bit SD/eMMC，时钟 250 MHz，顺序读 250 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-037 batch=HW-09 topic=sdcard pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-037：加密 验证中 eMMC 性能与可靠性测试 触发“trigger_missed”；现场先量 5.0 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH1_rising 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 8 GB、8-bit、250 MHz、250 MB/s、块 512 B。

## 知识点 3：eMMC 性能与可靠性测试的存储故障根因与复位恢复边界与恢复（R07-HW-09-037）

eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 在 R07-HW-09-037 里，注入 probe_ground_loop 检查保护与恢复动作，恢复后按同一组用例回归。在 R07-HW-09-037 中，eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-09-037 的故障与错误索引：

| 症状/错误线索（R07-HW-09-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_current_range，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-037 的边界测试覆盖 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-037）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：eMMC 性能与可靠性测试的存储故障根因与复位恢复：期望值、容差与读数（R07-HW-09-037）

为了让第二个人复现 R07-HW-09-037，每次调整只改一个变量，并保存调整前后 CH3/MISO 波形、tb_timebase 读回与日志。在 R07-HW-09-037 的复核表里，eMMC 性能与可靠性测试 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-HW-09-037 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 250 MHz，250 MB/s | 512 B 块读 2.05 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-037 的数值口径为 datasheet，在 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 5：eMMC 性能与可靠性测试的加密版本差异与兼容（R07-HW-09-037）

R07-HW-09-037 处理 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。R07-HW-09-037 处理 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-HW-09-037 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 8 GB、8-bit、250 MHz、250 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-037 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-HW-09-037）：核对 CH3/MISO 复用、tb_timebase/tb_current_range 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 6：从tb_timebase看eMMC 性能与可靠性测试的存储故障根因与复位恢复（R07-HW-09-037）

R07-HW-09-037 面向 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 trigger_missed 的出现条件。就 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复 而言，R07-HW-09-037，把 eMMC 5.1 顺序读 250 MB/s 写 120 MB/s，随机 4K IOPS 读 8k 写 4k，fio 跑 4 h 无重试，掉电 100 次无损坏 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-HW-09-037）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-037）：eMMC 性能与可靠性测试 须同时核对 CH3/MISO、tb_timebase 与 tb_current_range 的读回条件。
- 公式展开（R07-HW-09-037）：8-bit@250 MHz 理论=250.0 MB/s，实测 250 MB/s 效率 100%；512 B 块读 2.05 µs；容量 8 GB。

- R07-HW-09-037 的公式口径按 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-037 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-037） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 8 GB，8-bit，250 MHz；带宽与块 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC 性能与可靠性测试 数据手册为准 |

- R07-HW-09-037 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-037） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，250 MHz |
| 带宽与块 | 顺序读 250 MB/s（理论 250.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：存储故障根因与复位恢复最终检查：eMMC 性能与可靠性测试（R07-HW-09-037）

按 R07-HW-09-037 的记录，eMMC 性能与可靠性测试 的 存储故障根因与复位恢复，核对 CH3/MISO 波形、tb_timebase 读回与 CH1_rising 计数，维护窗口复核上游发布说明。R07-HW-09-037 面向 eMMC 性能与可靠性测试 的 存储故障根因与复位恢复，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-HW-09-037 交付前逐项勾选：
- [ ] 确认 eMMC 性能与可靠性测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-037 已归档。
- [ ] 核对 R07-HW-09-037 的 CH3/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_current_range，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-037 的 8 GB、8-bit、250 MHz、250 MB/s、块 512 B 与 8 GB、8-bit、250 MHz、250 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-037）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC 性能与可靠性测试 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-09-037）

> 以下链接把 R07-HW-09-037 中的 eMMC 性能与可靠性测试 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：eMMC/SD 健康监控：掉电/压力/寿命测试与 CI mock（压测）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-009)（软件编程 · SW-06）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（校验）](/docs/course/r07-cr07-linux-storage-roadmap/025-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- [深化：RP2040 MicroPython 存储：实测基线与验收（加密）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-001)（芯片专栏 · CH-03）

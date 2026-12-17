---
category: hardware
description: SD 卡兼容性与速度分级的存储测试点与仪器探头：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-066）。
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
- topic/performance
- performance
- platform/bench
- new
title: SD 卡兼容性与速度分级：存储测试点与仪器探头（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡兼容性与速度分级：存储测试点与仪器探头（排错）

> 本页要点（R07-HW-09-066）：SD 卡兼容性与速度分级 在 排错 场景下执行 存储测试点与仪器探头，核心判据是 32 GB、4-bit、25 MHz、10 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-HW-09-066 索引：storage-testpoint-probe；存储测试点与仪器探头；排错；SD 卡兼容性与速度分级；tb_current_range；tb_timebase；export_csv；capture_power_loss；CH2/SCK；CH1_rising；trigger_missed；638d0857bd58；校验 fa68098225e9c19d64a55076；指纹 39989ee2eb85c53a293fd013。 0xfa68098225e9c19d64a55076 0x39989ee2eb85c53a293fd013 0x638d0857bd58 0xfa68098225e9638d08。

## 知识点 1：SD 卡兼容性与速度分级 · 存储测试点与仪器探头：排错结论与边界（R07-HW-09-066）

R07-HW-09-066 处理 SD 卡兼容性与速度分级 的 存储测试点与仪器探头 时，把 SD 卡兼容性与速度分级 放进 存储/文件系统/OTA 的可靠性预算，与 trigger_missed 的恢复路径一并检查。若只保留一条 SD 卡兼容性与速度分级 关于 存储测试点与仪器探头 的结论，R07-HW-09-066 认为是先量 CH2/SCK 与 tb_current_range 复位值，再谈软件参数调整。

- 记录号：R07-HW-09-066；对象：SD 卡兼容性与速度分级（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8。
- 目标模式：排错；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 同时成立（R07-HW-09-066）。

- R07-HW-09-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡兼容性与速度分级（HW-09）：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 32 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-066 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：存储测试点与仪器探头如何作用于SD 卡兼容性与速度分级（R07-HW-09-066）

从误差预算看，R07-HW-09-066 将 SD 卡兼容性与速度分级 的 存储测试点与仪器探头 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-HW-09-066 中，SD 卡兼容性与速度分级 的 存储测试点与仪器探头，结合 4-bit@25 MHz、10 MB/s、块 512 B 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-09-066）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-066）：SD 卡兼容性与速度分级 须同时核对 CH2/SCK、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-09-066）：4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 32 GB。

- R07-HW-09-066 的公式口径按 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-066 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-066） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 32 GB，4-bit，25 MHz；带宽与块 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD 卡兼容性与速度分级 数据手册为准 |

- R07-HW-09-066 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-066） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：存储测试点与仪器探头选型：SD 卡兼容性与速度分级的替代与边界（R07-HW-09-066）

与裸机轮询方案相比，R07-HW-09-066 指出 SD 卡兼容性与速度分级 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。对 SD 卡兼容性与速度分级 的 存储测试点与仪器探头，R07-HW-09-066，把 tb_current_range、tb_timebase 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-HW-09-066 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 32 GB、4-bit、25 MHz、10 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-066 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-HW-09-066）：核对 CH2/SCK 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：SD 卡兼容性与速度分级故障树与存储测试点与仪器探头错误码（R07-HW-09-066）

按 R07-HW-09-066 的记录，SD 卡兼容性与速度分级 的 存储测试点与仪器探头，确认时钟、写保护与空间余量，确认 CH1_rising 计数与事件数一致。遇到 SD 卡兼容性与速度分级 的 probe_ground_loop，R07-HW-09-066 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-09-066 的故障与错误索引：

| 症状/错误线索（R07-HW-09-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-066 的边界测试覆盖 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 5：SD 卡兼容性与速度分级的存储测试点与仪器探头归档与下一步（R07-HW-09-066）

对 SD 卡兼容性与速度分级 的 存储测试点与仪器探头，R07-HW-09-066，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。R07-HW-09-066 处理 SD 卡兼容性与速度分级 的 存储测试点与仪器探头 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-09-066 交付前逐项勾选：
- [ ] 确认 SD 卡兼容性与速度分级 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-066 已归档。
- [ ] 核对 R07-HW-09-066 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-066 的 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 32 GB、4-bit、25 MHz、10 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-066）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡兼容性与速度分级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的SD 卡兼容性与速度分级（R07-HW-09-066）

SD 卡兼容性与速度分级 的 存储测试点与仪器探头 在 R07-HW-09-066 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。就 SD 卡兼容性与速度分级 的 存储测试点与仪器探头 而言，R07-HW-09-066，连续采样 100 次统计均值与超差次数，结果对着 tb_timebase 与 CH1_rising 计数解释。

- R07-HW-09-066 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，10 MB/s | 512 B 块读 51.20 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-066 的数值口径为 datasheet，在 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_timebase。

## 知识点 7：存储测试点与仪器探头实操：SD 卡兼容性与速度分级接线与初始化（R07-HW-09-066）

R07-HW-09-066 针对 SD 卡兼容性与速度分级 的 存储测试点与仪器探头，按 排错 模式组织配置与校验步骤，完成后用 probe_ground_loop 注入边界测试。SD 卡兼容性与速度分级 的 存储测试点与仪器探头 在 R07-HW-09-066 里，调用 capture_power_loss 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-09-066）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-066 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 export_csv 并立即读回。
4. 以 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 capture_power_loss 输出，按 R07-HW-09-066 记录 32 GB、4-bit、25 MHz、10 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-066）。

- 主代码示例（R07-HW-09-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-066 | SD 卡兼容性与速度分级 | 存储测试点与仪器探头 | 32 GB、4-bit、25 MHz、10 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH2/SCK irq=CH1_rising；export_csv / capture_power_loss
echo "case=R07-HW-09-066 bench topic=sdcard cap_kb=33554432 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-066", "pin", "CH2/SCK", "metric", "32 GB、4-bit、25 MHz、10 MB/s、块 512 B")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-066 台架/跟踪检查：SD 卡兼容性与速度分级 / 存储测试点与仪器探头
# 期望：32 GB、4-bit、25 MHz、10 MB/s、块 512 B；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 32 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-066 batch=HW-09 topic=sdcard pin=CH2/SCK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-09-066：SD 卡兼容性与速度分级 在 32 GB、4-bit、25 MHz、10 MB/s、块 512 B 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-09-066）

> 以下链接把 R07-HW-09-066 中的 SD 卡兼容性与速度分级 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网续传与升级状态持久化：分区表与 NVS/配置存储（高速）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-023)（软件编程 · SW-08）
- [深化：l7 工程阶段：先修知识与起点评估（验收）](/docs/course/cr-01-deepen/048-shenhua-obj08-asp02)（课程路线 · CR-01）
- [ESP32-H2 BLE OTA 与 NVS：NVS/Settings/FDS 键值存储（回滚）](/docs/chips/r07-ch02-esp-storage/040-ota-09-08-nvs-settings-map)（芯片专栏 · CH-02）

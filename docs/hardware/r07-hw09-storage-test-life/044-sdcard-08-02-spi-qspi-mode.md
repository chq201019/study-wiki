---
category: hardware
description: SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-078）。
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
- topic/qspi
- qspi
- topic/performance
- performance
- platform/bench
- new
title: SD 卡兼容性与速度分级：SPI/QSPI/OSPI 总线与时钟模式（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡兼容性与速度分级：SPI/QSPI/OSPI 总线与时钟模式（清单）

> 阅读提示：R07-HW-09-078 属于 硬件开发 · HW-09「存储测试与寿命验证：写入/擦除循环、掉电测试、读写速度、坏块扫描、数据保留、产线烧录/克隆」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-09-078 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；清单；SD 卡兼容性与速度分级；tb_scope_bw；tb_la_sample_rate；decode_spi；capture_power_loss；CH1/CS；CH1_rising；trigger_missed；33b0822f6fab；校验 775270559d149b7809d5d409；指纹 e50bb8cc4f9379b7280551bd。 0x775270559d149b7809d5d409 0xe50bb8cc4f9379b7280551bd 0x33b0822f6fab 0x775270559d1433b082。

## 知识点 1：SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式：清单适用条件（R07-HW-09-078）

R07-HW-09-078 处理 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 时，先固定 CH1/CS 电平与 tb_scope_bw 复位值，与 trigger_missed 的恢复路径一并检查。R07-HW-09-078 处理 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-09-078；对象：SD 卡兼容性与速度分级（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 同时成立（R07-HW-09-078）。

- R07-HW-09-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡兼容性与速度分级（HW-09）：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 decode_spi / capture_power_loss |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-078 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式数据表与误差（R07-HW-09-078）

按 R07-HW-09-078 的记录，SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，在 3.3 V 与 25±2°C 条件下测 64 GB、4-bit、25 MHz、10 MB/s、块 512 B，所有文件名包含记录号与日期。R07-HW-09-078 处理 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 时，对 SD 卡兼容性与速度分级 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-HW-09-078 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，10 MB/s | 512 B 块读 51.20 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | trigger_missed | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-078 的数值口径为 datasheet，在 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_la_sample_rate。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式最终检查：SD 卡兼容性与速度分级（R07-HW-09-078）

SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-09-078 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。量产前复核 SD 卡兼容性与速度分级，R07-HW-09-078 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-HW-09-078 交付前逐项勾选：
- [ ] 确认 SD 卡兼容性与速度分级 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-078 已归档。
- [ ] 核对 R07-HW-09-078 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-078 的 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-09-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-078）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡兼容性与速度分级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：SPI/QSPI/OSPI 总线与时钟模式的另一种实现（R07-HW-09-078）

在 R07-HW-09-078 中，SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，条件变化后重新核算余量。与裸机轮询方案相比，R07-HW-09-078 指出 SD 卡兼容性与速度分级 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-09-078 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、4-bit、25 MHz、10 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-078 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R07-HW-09-078）：核对 CH1/CS 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：SD 卡兼容性与速度分级接线、配置与代码（R07-HW-09-078）

面向 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-09-078 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-09-078 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-09-078）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-078 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 decode_spi 并立即读回。
4. 以 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 capture_power_loss 输出，按 R07-HW-09-078 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-078）。

- 主代码示例（R07-HW-09-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-078 | SD 卡兼容性与速度分级 | SPI/QSPI/OSPI 总线与时钟模式 | 64 GB、4-bit、25 MHz、10 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/CS irq=CH1_rising；decode_spi / capture_power_loss
echo "case=R07-HW-09-078 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-078", "pin", "CH1/CS", "metric", "64 GB、4-bit、25 MHz、10 MB/s、块 512 B")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-078 台架/跟踪检查：SD 卡兼容性与速度分级 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 GB、4-bit、25 MHz、10 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 sample_rate_overflow，再记录 64 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-078 batch=HW-09 topic=sdcard pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-078：清单 验证中 SD 卡兼容性与速度分级 触发“trigger_missed”；现场先量 3.3 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH1_rising 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 64 GB、4-bit、25 MHz、10 MB/s、块 512 B。

## 知识点 6：从tb_scope_bw看SD 卡兼容性与速度分级的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-09-078）

若把 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 写成初始化序列，R07-HW-09-078 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。在 R07-HW-09-078 中，SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，把 decode_spi 与 capture_power_loss 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-09-078）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-078）：SD 卡兼容性与速度分级 须同时核对 CH1/CS、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-HW-09-078）：4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 64 GB。

- R07-HW-09-078 的公式口径按 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-078 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-078） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，4-bit，25 MHz；带宽与块 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡兼容性与速度分级 数据手册为准 |

- R07-HW-09-078 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-078） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：排错路径：SPI/QSPI/OSPI 总线与时钟模式与tb_la_sample_rate（R07-HW-09-078）

R07-HW-09-078 处理 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式 时，用 decode_spi 返回值与日志时间戳对齐，避免反复复位掩盖根因。R07-HW-09-078 针对 SD 卡兼容性与速度分级 的 SPI/QSPI/OSPI 总线与时钟模式，对比正常与失败现场的 tb_scope_bw 读回，确认 CH1_rising 计数与事件数一致。

- R07-HW-09-078 的故障与错误索引：

| 症状/错误线索（R07-HW-09-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-078 的边界测试覆盖 64 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-078）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-09-078）

> 以下链接把 R07-HW-09-078 中的 SD 卡兼容性与速度分级 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（长稳）](/docs/software/r07-sw04-fs-powerloss-principles/060-filesystem-14-03-flash-driver-jedec)（软件编程 · SW-04）
- [硬件路线第 4 站 eMMC 电路：常见卡点与突破（双分区）](/docs/course/r07-cr05-hardware-storage-roadmap/059-sdcard-04-16-storage-stuck-points)（课程路线 · CR-05）
- [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/030-ota-06-14-uboot-rootfs-map)（芯片专栏 · CH-04）

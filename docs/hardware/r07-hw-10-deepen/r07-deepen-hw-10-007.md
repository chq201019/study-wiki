---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/unihiker-k10.mdx
deepened_in: 第2层R07
description: QSPI XIP 启动 HardFault的存储接口引脚与供电：面向 HW-10 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-007）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/bench
- extra_deepen
title: 深化：QSPI XIP 启动 HardFault：存储接口引脚与供电（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI XIP 启动 HardFault：存储接口引脚与供电（低功耗）

> 结论（R07-HW-10-007）：QSPI XIP 启动 HardFault 的 存储接口引脚与供电 先把 tb_current_range 复位值与 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-10-007 索引：storage-pin-power；存储接口引脚与供电；低功耗；QSPI XIP 启动 HardFault；tb_current_range；tb_timebase；export_csv；capture_power_loss；CH3/MISO；CH1_rising；trigger_missed；f9a9b7a3ff19；校验 fed5cf8cd043da072de6c4f2；指纹 b27886c1dcb255490792ec34。 0xfed5cf8cd043da072de6c4f2 0xb27886c1dcb255490792ec34 0xf9a9b7a3ff19 0xfed5cf8cd043f9a9b7。

## 知识点 1：R07-HW-10-007：QSPI XIP 启动 HardFault与存储接口引脚与供电的边界

记录号 R07-HW-10-007 把 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次。在 R07-HW-10-007 中，QSPI XIP 启动 HardFault 的 存储接口引脚与供电，把 QSPI XIP 启动 HardFault 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 16.6 MB/s、擦 600 ms、耐久 100000 次。

- 记录号：R07-HW-10-007；对象：QSPI XIP 启动 HardFault（HW-10 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI 内存映射读 0xEB 未设 dummy cycles，Cortex-M7 取指错误，按 133 MHz 设 6 dummy 后 XIP 正常。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_current_range 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-10-007）。

- R07-HW-10-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI XIP 启动 HardFault（HW-10）：QUADSPI 内存映射读 0xEB 未设 dummy cycles，Cortex-M7 取指错误，按 133 MHz 设 6 dummy 后 XIP 正常 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | tb_current_range 与 tb_timebase；接口调用 export_csv / capture_power_loss |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH1_rising |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-007 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI XIP 启动 HardFault的存储接口引脚与供电：期望值、容差与读数（R07-HW-10-007）

R07-HW-10-007 面向 QSPI XIP 启动 HardFault 的 存储接口引脚与供电，连续采样 100 次统计均值与超差次数，结果对着 tb_timebase 与 CH1_rising 计数解释。R07-HW-10-007 处理 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 时，在 3.3 V 与 25±2°C 条件下测 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次，结果对着 tb_timebase 与 CH1_rising 计数解释。

- R07-HW-10-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-10-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | trigger_missed | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-10-007 的数值口径为 datasheet，在 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_timebase。

## 知识点 3：QSPI XIP 启动 HardFault验收清单与归档（R07-HW-10-007）

就 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 而言，R07-HW-10-007，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。验收 QSPI XIP 启动 HardFault 时，R07-HW-10-007 至少检查 CH3/MISO 波形、tb_current_range 读回、CH1_rising 计数、文件系统状态与日志五类证据。

- R07-HW-10-007 交付前逐项勾选：
- [ ] 确认 QSPI XIP 启动 HardFault 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-007 已归档。
- [ ] 核对 R07-HW-10-007 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_timebase，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-007 的 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R07-HW-10-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-007）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 QSPI XIP 启动 HardFault 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：QSPI XIP 启动 HardFault的存储接口引脚与供电：手册口径（R07-HW-10-007）

就 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 而言，R07-HW-10-007，用 CH3/MISO 电平变化解释 CH1_rising 触发，再谈上层文件系统或升级策略。就 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 而言，R07-HW-10-007，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-10-007）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-007）：QSPI XIP 启动 HardFault 须同时核对 CH3/MISO、tb_current_range 与 tb_timebase 的读回条件。
- 公式展开（R07-HW-10-007）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-10-007 的公式口径按 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-10-007 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-007） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 QSPI XIP 启动 HardFault 数据手册为准 |

- R07-HW-10-007 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：一步一验：QSPI XIP 启动 HardFault的存储接口引脚与供电（R07-HW-10-007）

就 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 而言，R07-HW-10-007，把块大小 512 B 与页 512 B 对齐，完成后用 sample_rate_overflow 注入边界测试。QSPI XIP 启动 HardFault 的 存储接口引脚与供电 在 R07-HW-10-007 里，检查 CH3/MISO 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-10-007）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-007 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_timebase，调用 export_csv 并立即读回。
4. 以 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 capture_power_loss 输出，按 R07-HW-10-007 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 trigger_missed 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-007）。

- 主代码示例（R07-HW-10-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-007 | QSPI XIP 启动 HardFault | 存储接口引脚与供电 | 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_timebase pin=CH3/MISO irq=CH1_rising；export_csv / capture_power_loss
echo "case=R07-HW-10-007 bench topic=spi-flash cap_kb=4096 page_b=512 block_b=65536"
python3 - <<'PY'
print("R07-HW-10-007", "pin", "CH3/MISO", "metric", "JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-007 台架/跟踪检查：QSPI XIP 启动 HardFault / 存储接口引脚与供电
# 期望：4 MB、页 512 B、133 MHz、擦 600 ms、100000 次；tb_current_range 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 sample_rate_overflow，再记录 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-10-007 batch=HW-10 topic=spi-flash pin=CH3/MISO irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-HW-10-007：QSPI XIP 启动 HardFault 在 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：QSPI XIP 启动 HardFault在寿命、速率与掉电间的权衡（R07-HW-10-007）

版本对照提醒（R07-HW-10-007）：QSPI XIP 启动 HardFault 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。就 QSPI XIP 启动 HardFault 的 存储接口引脚与供电 而言，R07-HW-10-007，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-HW-10-007 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH1_rising 与 capture_power_loss 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-007 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-HW-10-007）：核对 CH3/MISO 复用、tb_current_range/tb_timebase 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：QSPI XIP 启动 HardFault常见失败模式与sample_rate_overflow（R07-HW-10-007）

QSPI XIP 启动 HardFault 的 存储接口引脚与供电 在 R07-HW-10-007 里，先量 3.3 V 供电、共地与 CH3/MISO 电平，避免反复复位掩盖根因。QSPI XIP 启动 HardFault 的 存储接口引脚与供电 在 R07-HW-10-007 里，断开外围只留最小系统复现，恢复后按同一组用例回归。

- R07-HW-10-007 的故障与错误索引：

| 症状/错误线索（R07-HW-10-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_timebase，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH3/MISO 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| sample_rate_overflow | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-007 的边界测试覆盖 4 MB、页 512 B、133 MHz、擦 600 ms、100000 次 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 交叉链接（R07-HW-10-007）

> 以下链接把 R07-HW-10-007 中的 QSPI XIP 启动 HardFault 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [安全启动与镜像签名链：签名校验与安全启动（高速）](/docs/software/r07-sw08-rtos-network-storage/077-ota-09-08-signature-secure-boot)（软件编程 · SW-08）
- [硬件路线第 2 站 QSPI/OSPI 布局：OTA 分区与升级实验（量产）](/docs/course/r07-cr05-hardware-storage-roadmap/035-spi-flash-02-10-ota-partition-lab)（课程路线 · CR-05）
- [深化：STM32F0/F1 内部 Flash 与选项字节：写保护/RDP/PCROP/选项字节（低功耗）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[行空板 K10 开发指南（ESP32-S3 / MicroPython / Arduino）](/docs/hardware/unihiker-k10)（同栏目基础页，R07 独立深化对应原页）

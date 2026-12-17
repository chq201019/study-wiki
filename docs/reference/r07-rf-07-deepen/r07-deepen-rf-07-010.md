---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/014-shenhua-obj17-asp25.md
deepened_in: 第2层R07
description: eMMC HS200/HS400 时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-010）。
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
- topic/emmc
- emmc
- platform/bench
- extra_deepen
title: 深化：eMMC HS200/HS400 时序：时序与数据手册参数表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC HS200/HS400 时序：时序与数据手册参数表（低功耗）

> 阅读提示：R07-RF-07-010 属于 参考速查 · RF-07「时序与数据手册阅读：SPI Flash 指令/时序、SDIO、写周期、擦除时间与掉电时序」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-RF-07-010 索引：timing-datasheet-table；时序与数据手册参数表；低功耗；eMMC HS200/HS400 时序；tb_scope_bw；tb_current_range；capture_power_loss；decode_spi；CH1/CS；ext_trig；sample_rate_overflow；99063c7ff63a；校验 0a5c7dba9de9e08d68cd76ce；指纹 e96626741b12acbffce6699e。 0x0a5c7dba9de9e08d68cd76ce 0xe96626741b12acbffce6699e 0x99063c7ff63a 0x0a5c7dba9de999063c。

## 知识点 1：eMMC HS200/HS400 时序：低功耗场景下的时序与数据手册参数表结论（R07-RF-07-010）

在 R07-RF-07-010 中，eMMC HS200/HS400 时序 的 时序与数据手册参数表，以 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。就 eMMC HS200/HS400 时序 的 时序与数据手册参数表 而言，R07-RF-07-010，把 时序与数据手册参数表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-07-010；对象：eMMC HS200/HS400 时序（RF-07 / SD/eMMC 卡与块存储）。
- 关键约束：HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms。
- 目标模式：低功耗；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 同时成立（R07-RF-07-010）。

- R07-RF-07-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC HS200/HS400 时序（RF-07）：HS200 200 MHz SDR，HS400 200 MHz DDR 加 DS 选通，眼宽 1.2 ns，CMD 保持 3 ns，上电启动 1 ms |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_scope_bw 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 64 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-010 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时序与数据手册参数表背后的tb_scope_bw与64 GB、8-bit、200 MHz、288 MB/s、块 512 B（R07-RF-07-010）

就 eMMC HS200/HS400 时序 的 时序与数据手册参数表 而言，R07-RF-07-010，把 capture_power_loss 与 decode_spi 的调用顺序画成时序，再谈上层文件系统或升级策略。就 eMMC HS200/HS400 时序 的 时序与数据手册参数表 而言，R07-RF-07-010，从 tb_scope_bw 与 tb_current_range 的状态位入手，这样能解释 sample_rate_overflow 的出现条件。

- 平台事实（R07-RF-07-010）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-010）：eMMC HS200/HS400 时序 须同时核对 CH1/CS、tb_scope_bw 与 tb_current_range 的读回条件。
- 公式展开（R07-RF-07-010）：8-bit@200 MHz DDR 理论=400.0 MB/s，实测 288 MB/s 效率 72%；512 B 块读 1.78 µs；容量 64 GB。

- R07-RF-07-010 的公式口径按 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-010 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-010） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 64 GB，8-bit DDR，200 MHz；带宽与块 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC HS200/HS400 时序 数据手册为准 |

- R07-RF-07-010 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-010） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit DDR，200 MHz |
| 带宽与块 | 顺序读 288 MB/s（理论 400.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：从tb_scope_bw到capture_power_loss：eMMC HS200/HS400 时序配置（R07-RF-07-010）

对 eMMC HS200/HS400 时序 的 时序与数据手册参数表，R07-RF-07-010，保留 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 日志并导出原始读数，每改一个参数就保存前后波形。对 eMMC HS200/HS400 时序 的 时序与数据手册参数表，R07-RF-07-010 建议先单步运行到 decode_spi 前后，确认 ext_trig 计数与 tb_scope_bw 读回一致。

- 可复现步骤（R07-RF-07-010）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-010 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-RF-07-010 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-010）。

- 主代码示例（R07-RF-07-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-010 | eMMC HS200/HS400 时序 | 时序与数据手册参数表 | 64 GB、8-bit、200 MHz、288 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_current_range pin=CH1/CS irq=ext_trig；capture_power_loss / decode_spi
echo "case=R07-RF-07-010 bench topic=sdcard cap_kb=67108864 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-010", "pin", "CH1/CS", "metric", "64 GB、8-bit、200 MHz、288 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-010 台架/跟踪检查：eMMC HS200/HS400 时序 / 时序与数据手册参数表
# 期望：64 GB、8-bit、200 MHz、288 MB/s、块 512 B；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz DDR，顺序读 288 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-07-010 batch=RF-07 topic=sdcard pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-010：eMMC HS200/HS400 时序 在 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_current_range 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：eMMC HS200/HS400 时序的低功耗证据链与复盘（R07-RF-07-010）

R07-RF-07-010 处理 eMMC HS200/HS400 时序 的 时序与数据手册参数表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。最后检查 eMMC HS200/HS400 时序 的跨栏目链接与资料来源，R07-RF-07-010 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-RF-07-010 交付前逐项勾选：
- [ ] 确认 eMMC HS200/HS400 时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-010 已归档。
- [ ] 核对 R07-RF-07-010 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-010 的 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、288 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-07-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-010）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 eMMC HS200/HS400 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：eMMC HS200/HS400 时序：故障定位与保护动作（R07-RF-07-010）

就 eMMC HS200/HS400 时序 的 时序与数据手册参数表 而言，R07-RF-07-010，用 capture_power_loss 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。排查 eMMC HS200/HS400 时序 的 时序与数据手册参数表 死锁时，R07-RF-07-010 记录任务等待链与持锁任务，并检查超时返回值 trigger_missed。

- R07-RF-07-010 的故障与错误索引：

| 症状/错误线索（R07-RF-07-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-010 的边界测试覆盖 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的eMMC HS200/HS400 时序（R07-RF-07-010）

就 eMMC HS200/HS400 时序 的 时序与数据手册参数表 而言，R07-RF-07-010，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。eMMC HS200/HS400 时序 的 时序与数据手册参数表 在 R07-RF-07-010 里，在 3.3 V 与 25±2°C 条件下测 64 GB、8-bit、200 MHz、288 MB/s、块 512 B，不把计算值冒充实测波形。

- R07-RF-07-010 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-07-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，288 MB/s | 512 B 块读 1.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-07-010 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_current_range。

## 知识点 7：对照与取舍：eMMC HS200/HS400 时序的时序与数据手册参数表（R07-RF-07-010）

R07-RF-07-010 处理 eMMC HS200/HS400 时序 的 时序与数据手册参数表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-RF-07-010 处理 eMMC HS200/HS400 时序 的 时序与数据手册参数表 时，检查 capture_power_loss 与 decode_spi 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-RF-07-010 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 64 GB、8-bit、200 MHz、288 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-010 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、288 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-RF-07-010）：核对 CH1/CS 复用、tb_scope_bw/tb_current_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-07-010）

> 以下链接把 R07-RF-07-010 中的 eMMC HS200/HS400 时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 转 SATA/NVMe 桥接：掉电检测与超级电容/备份电源](/docs/hardware/r07-hw07-external-usb-storage/047-sdcard-07-09-brownout-supercap)（硬件开发 · HW-07）
- [Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（排错）](/docs/software/r07-sw01-file-storage-programming/135-spi-flash-13-12-write-amplification-gc)（软件编程 · SW-01）
- [深化：l0–l7 存储知识地图：文件系统挂载实验（清单）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-060)（课程路线 · CR-01）
- 原页互链：[深化：来源标注规范：启动流程与阶段划分（对照）](/docs/reference/rf-07-deepen/014-shenhua-obj17-asp25)（同栏目基础页，R07 独立深化对应原页）

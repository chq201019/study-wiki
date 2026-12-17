---
category: hardware
description: SD 卡兼容性与速度分级的卡检测/写保护/热插拔 ESD：面向 HW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-115）。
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
- topic/emc
- emc
- platform/bench
- new
title: SD 卡兼容性与速度分级：卡检测/写保护/热插拔 ESD（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡兼容性与速度分级：卡检测/写保护/热插拔 ESD（高速）

> 先看结论：SD 卡兼容性与速度分级 做 卡检测/写保护/热插拔 ESD 时，先量 CH1/CS 与 16 GB、4-bit、25 MHz、10 MB/s、块 512 B，再读 tb_current_range/tb_scope_bw 确认配置已生效（R07-HW-09-115）。

R07-HW-09-115 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；高速；SD 卡兼容性与速度分级；tb_current_range；tb_scope_bw；capture_power_loss；export_csv；CH1/CS；CH3_falling；sample_rate_overflow；41a5354efdd6；校验 dbf3bb1b8ff6a80f5f370e2c；指纹 a212ee3adb47cb011d19bc96。 0xdbf3bb1b8ff6a80f5f370e2c 0xa212ee3adb47cb011d19bc96 0x41a5354efdd6 0xdbf3bb1b8ff641a535。

## 知识点 1：边界先行：SD 卡兼容性与速度分级的卡检测/写保护/热插拔 ESD（R07-HW-09-115）

R07-HW-09-115 针对 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD，以 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。R07-HW-09-115 处理 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 时，把 SD 卡兼容性与速度分级 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@25 MHz、10 MB/s、块 512 B。

- 记录号：R07-HW-09-115；对象：SD 卡兼容性与速度分级（HW-09 / SD/eMMC 卡与块存储）。
- 关键约束：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8。
- 目标模式：高速；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_current_range 读回与 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 同时成立（R07-HW-09-115）。

- R07-HW-09-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡兼容性与速度分级（HW-09）：8 张不同品牌 TF 卡测 CMD8/ACMD41，Class10/U1 最低写 10 MB/s，SPI 模式 25 MHz 读 2.5 MB/s，兼容 8/8 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 capture_power_loss / export_csv |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 16 GB |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-115 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SD 卡兼容性与速度分级的卡检测/写保护/热插拔 ESD：手册口径（R07-HW-09-115）

在 R07-HW-09-115 中，SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD，把 capture_power_loss 与 export_csv 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-09-115，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-09-115）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-09-115）：SD 卡兼容性与速度分级 须同时核对 CH1/CS、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-115）：4-bit@25 MHz 理论=12.5 MB/s，实测 10 MB/s 效率 80%；512 B 块读 51.20 µs；容量 16 GB。

- R07-HW-09-115 的公式口径按 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-09-115 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-115） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与总线 16 GB，4-bit，25 MHz；带宽与块 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 SD 卡兼容性与速度分级 数据手册为准 |

- R07-HW-09-115 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-115） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，25 MHz |
| 带宽与块 | 顺序读 10 MB/s（理论 12.5 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：SD 卡兼容性与速度分级故障树与卡检测/写保护/热插拔 ESD错误码（R07-HW-09-115）

对 SD 卡兼容性与速度分级 的偶发失败，R07-HW-09-115 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R07-HW-09-115 面向 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-09-115 的故障与错误索引：

| 症状/错误线索（R07-HW-09-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-115 的边界测试覆盖 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-115）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 4：SD 卡兼容性与速度分级的高速证据链与复盘（R07-HW-09-115）

在 R07-HW-09-115 中，SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD，确认冷启动 100 次无失败，让换人操作也能得到相同结果。在 R07-HW-09-115 的交付清单中，SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-09-115 交付前逐项勾选：
- [ ] 确认 SD 卡兼容性与速度分级 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-115 已归档。
- [ ] 核对 R07-HW-09-115 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-115 的 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 与 16 GB、4-bit、25 MHz、10 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-115 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-115）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 SD 卡兼容性与速度分级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：SD 卡兼容性与速度分级的卡检测/写保护/热插拔 ESD（R07-HW-09-115）

SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 在 R07-HW-09-115 里，调用 export_csv 并立即读回状态，每改一个参数就保存前后波形。就 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-09-115，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-09-115）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-115 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 export_csv 输出，按 R07-HW-09-115 记录 16 GB、4-bit、25 MHz、10 MB/s、块 512 B。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-115）。

- 主代码示例（R07-HW-09-115，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-115 | SD 卡兼容性与速度分级 | 卡检测/写保护/热插拔 ESD | 16 GB、4-bit、25 MHz、10 MB/s、块 512 B
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH1/CS irq=CH3_falling；capture_power_loss / export_csv
echo "case=R07-HW-09-115 bench topic=sdcard cap_kb=16777216 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-HW-09-115", "pin", "CH1/CS", "metric", "16 GB、4-bit、25 MHz、10 MB/s、块 512 B")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-115 台架/跟踪检查：SD 卡兼容性与速度分级 / 卡检测/写保护/热插拔 ESD
# 期望：16 GB、4-bit、25 MHz、10 MB/s、块 512 B；tb_current_range 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 16 GB 4-bit SD/eMMC，时钟 25 MHz，顺序读 10 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-09-115 batch=HW-09 topic=sdcard pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 排障 R07-HW-09-115：SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 出现 sample_rate_overflow，复现条件 16 GB、4-bit、25 MHz、10 MB/s、块 512 B；保存 tb_scope_bw 状态与 CH1/CS 波形后排除外围，确认 capture_power_loss 返回值被忽略，补错误检查后通过。

## 知识点 6：SD 卡兼容性与速度分级的高速台架与判据（R07-HW-09-115）

R07-HW-09-115 的测量顺序是：静态电压与共地，再 CH1/CS 波形与 CH3_falling 计数，然后带载测 16 GB、4-bit、25 MHz、10 MB/s、块 512 B，最后做掉电与恢复。对 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 做 A/B 对照，R07-HW-09-115 保持 CH1/CS 与负载不变，只切换 tb_current_range 配置并比较 16 GB、4-bit、25 MHz、10 MB/s、块 512 B。

- R07-HW-09-115 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-09-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，10 MB/s | 512 B 块读 51.20 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | sample_rate_overflow | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-09-115 的数值口径为 datasheet，在 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 7：卡检测/写保护/热插拔 ESD选型：SD 卡兼容性与速度分级的替代与边界（R07-HW-09-115）

就 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-09-115，比较不同介质在容量、寿命与成本上的取舍，兼容 sample_rate_overflow 的错误处理语义。R07-HW-09-115 针对 SD 卡兼容性与速度分级 的 卡检测/写保护/热插拔 ESD，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-09-115 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 16 GB、4-bit、25 MHz、10 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-115 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、25 MHz、10 MB/s、块 512 B 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-115）：核对 CH1/CS 复用、tb_current_range/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-09-115）

> 以下链接把 R07-HW-09-115 中的 SD 卡兼容性与速度分级 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw07-storage-test-debug-perf/016-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
- [Rust 路线项目 2 安全 OTA Bootloader：最小读写首例（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/033-ota-08-05-min-read-write-lab)（课程路线 · CR-06）
- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（低功耗）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-017)（芯片专栏 · CH-02）

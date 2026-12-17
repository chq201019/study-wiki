---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/027-shenhua-obj08-asp02.md
deepened_in: 第2层R07
description: 存储温循与湿热测试的擦除块/页大小与地址映射：面向 HW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-09-026）。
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
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/bench
- extra_deepen
title: 深化：存储温循与湿热测试：擦除块/页大小与地址映射（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：存储温循与湿热测试：擦除块/页大小与地址映射（掉电）

> 先看结论：存储温循与湿热测试 做 擦除块/页大小与地址映射 时，先量 CH2/SCK 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16，再读 tb_current_range/tb_scope_bw 确认配置已生效（R07-HW-09-026）。

R07-HW-09-026 索引：erase-page-map；擦除块/页大小与地址映射；掉电；存储温循与湿热测试；tb_current_range；tb_scope_bw；capture_power_loss；decode_spi；CH2/SCK；ext_trig；sample_rate_overflow；00e3fe881c78；校验 85073930f74de85f401bfac3；指纹 68c55ffef64df906cb789500。 0x85073930f74de85f401bfac3 0x68c55ffef64df906cb789500 0x00e3fe881c78 0x85073930f74d00e3fe。

## 知识点 1：存储温循与湿热测试 · 擦除块/页大小与地址映射：掉电结论与边界（R07-HW-09-026）

R07-HW-09-026 处理 存储温循与湿热测试 的 擦除块/页大小与地址映射 时，先核对 −40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏，记录对象、固件版本与测试温度。开始 存储温循与湿热测试 的 擦除块/页大小与地址映射 之前，R07-HW-09-026 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-HW-09-026；对象：存储温循与湿热测试（HW-09 / 文件系统与掉电一致性）。
- 关键约束：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏。
- 目标模式：掉电；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_current_range 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-09-026）。

- R07-HW-09-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储温循与湿热测试（HW-09）：−40°C 至 85°C 温循 100 次，85°C/85% RH 湿热 500 h，Flash 读 ID 正常，EEPROM 数据保持，SD 卡无损坏 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_current_range 与 tb_scope_bw；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-09-026 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：存储温循与湿热测试的擦除块/页大小与地址映射（R07-HW-09-026）

R07-HW-09-026 针对 存储温循与湿热测试 的 擦除块/页大小与地址映射，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。在 R07-HW-09-026 中，存储温循与湿热测试 的 擦除块/页大小与地址映射，先执行 capture_power_loss 完成最小初始化，失败时按 sample_rate_overflow 分支记录现场。

- 可复现步骤（R07-HW-09-026）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-09-026 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_current_range、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-HW-09-026 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-HW-09-026）。

- 主代码示例（R07-HW-09-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-09-026 | 存储温循与湿热测试 | 擦除块/页大小与地址映射 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_current_range reg2=tb_scope_bw pin=CH2/SCK irq=ext_trig；capture_power_loss / decode_spi
echo "case=R07-HW-09-026 bench topic=filesystem cap_kb=256 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-HW-09-026", "pin", "CH2/SCK", "metric", "块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-HW-09-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-09-026 台架/跟踪检查：存储温循与湿热测试 / 擦除块/页大小与地址映射
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；tb_current_range 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-09-026 batch=HW-09 topic=filesystem pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-09-026：掉电 验证中 存储温循与湿热测试 触发“sample_rate_overflow”；现场先量 1.8 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 ext_trig 与日志，读回 tb_current_range 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 3：存储温循与湿热测试在寿命、速率与掉电间的权衡（R07-HW-09-026）

存储温循与湿热测试 的 擦除块/页大小与地址映射 在 R07-HW-09-026 里，检查 capture_power_loss 与 decode_spi 的超时单位与返回码，最终以台架数据而非文档标称值决策。对 存储温循与湿热测试 的 擦除块/页大小与地址映射，R07-HW-09-026，用同一组 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 用例做移植回归，兼容 sample_rate_overflow 的错误处理语义。

- R07-HW-09-026 的跨平台与替代方案对照：

| 对照维度（R07-HW-09-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_current_range、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-09-026 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-HW-09-026）：核对 CH2/SCK 复用、tb_current_range/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：存储温循与湿热测试放行清单与维护要点（R07-HW-09-026）

在 R07-HW-09-026 的交付清单中，存储温循与湿热测试 的 擦除块/页大小与地址映射 需注明测试温度、供电电压与固件/SDK 精确版本号。面向后续维护，R07-HW-09-026 在文档中写明 tb_current_range 的敏感位、CH2/SCK 的复用冲突与 sample_rate_overflow 的恢复步骤。

- R07-HW-09-026 交付前逐项勾选：
- [ ] 确认 存储温循与湿热测试 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-09-026 已归档。
- [ ] 核对 R07-HW-09-026 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_current_range 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-09-026 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-HW-09-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-09-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-09-026）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 存储温循与湿热测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：存储温循与湿热测试的擦除块/页大小与地址映射（R07-HW-09-026）

对 存储温循与湿热测试，R07-HW-09-026 提醒容量与页大小是两回事：capture_power_loss 的参数须与 CH2/SCK 电平及 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 匹配。对 存储温循与湿热测试 的 擦除块/页大小与地址映射，R07-HW-09-026，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-09-026）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-09-026）：存储温循与湿热测试 须同时核对 CH2/SCK、tb_current_range 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-09-026）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-09-026 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-09-026 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-09-026） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 存储温循与湿热测试 数据手册为准 |

- R07-HW-09-026 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-09-026） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：存储温循与湿热测试的掉电台架与判据（R07-HW-09-026）

在 R07-HW-09-026 的复核表里，存储温循与湿热测试 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。对 存储温循与湿热测试 的 擦除块/页大小与地址映射，R07-HW-09-026，对 存储温循与湿热测试 做空载与带载 A/B 对照，结果对着 tb_scope_bw 与 ext_trig 计数解释。

- R07-HW-09-026 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-09-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | sample_rate_overflow | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-09-026 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 7：从ext_trig查存储温循与湿热测试的擦除块/页大小与地址映射异常（R07-HW-09-026）

对 存储温循与湿热测试 的 擦除块/页大小与地址映射，R07-HW-09-026，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-HW-09-026 处理 存储温循与湿热测试 的 擦除块/页大小与地址映射 时，用 capture_power_loss 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-HW-09-026 的故障与错误索引：

| 症状/错误线索（R07-HW-09-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_current_range 未使能 | 读回 tb_current_range 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-09-026 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-09-026）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R07-HW-09-026）

> 以下链接把 R07-HW-09-026 中的 存储温循与湿热测试 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr LittleFS 分区挂载：RTOS 文件系统与并发访问（低功耗）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-002)（软件编程 · SW-08）
- [能力地图与自评分级：原子写与掉电实验（量产）](/docs/course/r07-cr10-production-interview/049-filesystem-05-08-atomic-powerloss-lab)（课程路线 · CR-10）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
- 原页互链：[深化：QFN 焊接与检查：核心原理与工作机制（对照）](/docs/hardware/hw-09-deepen/027-shenhua-obj08-asp02)（同栏目基础页，R07 独立深化对应原页）

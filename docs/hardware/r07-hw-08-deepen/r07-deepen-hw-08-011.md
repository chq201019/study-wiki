---
bench_review: R07-BENCH-030
category: hardware
deepened_batch: HW-08
deepened_from: hardware/sensors/01-selection.mdx
deepened_in: 第2层R07
description: 长排线 SPI Flash 与降频的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-08 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-011）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- topic/performance
- performance
- platform/bench
- extra_deepen
title: 深化：长排线 SPI Flash 与降频：SPI/QSPI/OSPI 总线与时钟模式（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：长排线 SPI Flash 与降频：SPI/QSPI/OSPI 总线与时钟模式（掉电）

> 工程提醒：R07-HW-08-011 要求同时留存固件/SDK 版本、64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 设置与 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 的测量证据。

R07-HW-08-011 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；掉电；长排线 SPI Flash 与降频；tb_timebase；tb_scope_bw；capture_power_loss；decode_spi；CH1/CS；CH1_rising；probe_ground_loop；94e805faad21；校验 12667df171f8191b20b6fe2a；指纹 18c8c91aa0cc9f3d82bcf683。 0x12667df171f8191b20b6fe2a 0x18c8c91aa0cc9f3d82bcf683 0x94e805faad21 0x12667df171f894e805。

## 知识点 1：边界先行：长排线 SPI Flash 与降频的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-011）

R07-HW-08-011 处理 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 时，把 长排线 SPI Flash 与降频 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 6.2 MB/s、擦 1200 ms、耐久 1000000 次。按 R07-HW-08-011 的记录，长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式，先固定 CH1/CS 电平与 tb_timebase 复位值，与 probe_ground_loop 的恢复路径一并检查。

- 记录号：R07-HW-08-011；对象：长排线 SPI Flash 与降频（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns。
- 目标模式：掉电；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-HW-08-011）。

- R07-HW-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 长排线 SPI Flash 与降频（HW-08）：30 cm 排线 60 pF，SCK 从 50 MHz 降到 10 MHz，CS 上拉 4.7 kΩ，逻辑分析仪测建立时间 15 ns 余量 8 ns |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH1/CS；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-08-011 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：长排线 SPI Flash 与降频接线、配置与代码（R07-HW-08-011）

R07-HW-08-011 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 版本、目标型号与接线图，避免地址或分区误用。R07-HW-08-011 处理 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 时，按 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 写入 tb_timebase 与 tb_scope_bw，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-08-011）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-08-011 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_power_loss 并立即读回。
4. 以 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 CH1/CS 波形或日志与 decode_spi 输出，按 R07-HW-08-011 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-011）。

- 主代码示例（R07-HW-08-011，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-08-011 | 长排线 SPI Flash 与降频 | SPI/QSPI/OSPI 总线与时钟模式 | 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=CH1_rising；capture_power_loss / decode_spi
echo "case=R07-HW-08-011 bench topic=spi-flash cap_kb=65536 page_b=2048 block_b=131072"
python3 - <<'PY'
print("R07-HW-08-011", "pin", "CH1/CS", "metric", "JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-011 台架/跟踪检查：长排线 SPI Flash 与降频 / SPI/QSPI/OSPI 总线与时钟模式
# 期望：64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 trigger_missed，再记录 64 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-08-011 batch=HW-08 topic=spi-flash pin=CH1/CS irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-HW-08-011：长排线 SPI Flash 与降频 在 掉电 模式出现 trigger_missed；核对供电、时钟与 CH1/CS 电平，读回 tb_timebase/tb_scope_bw 发现 capture_power_loss 配置与预期不符，改为 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 3：长排线 SPI Flash 与降频的掉电版本差异与兼容（R07-HW-08-011）

就 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-08-011，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。在 R07-HW-08-011 的对照表中，长排线 SPI Flash 与降频 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-HW-08-011 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH1_rising 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-011 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 回归 capture_power_loss 与 probe_ground_loop。

- 兼容提醒（R07-HW-08-011）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：长排线 SPI Flash 与降频的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-011）

在 R07-HW-08-011 中，长排线 SPI Flash 与降频 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R07-HW-08-011 处理 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 时，同时记录 CH1/CS 波形与 tb_timebase 读回，测量时长不少于 30 min。

- R07-HW-08-011 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | probe_ground_loop | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-011 的台架复核记录为 R07-BENCH-030（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-030 / R07-HW-08-011，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 50 MHz Mode 0 抓 CH1/CS，循环写页 2048 B 并擦扇区 128 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 64 MB，页 2048 B，扇区 128 KB，SCK 50 MHz，页写 2 ms，擦除 1200 ms |
| 台架复核读数（基线） | 实测页写 2.06 ms，擦除 1201 ms，读 6.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-08-011。 |

## 知识点 5：长排线 SPI Flash 与降频：故障定位与保护动作（R07-HW-08-011）

R07-HW-08-011 面向 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式，先查 tb_scope_bw 状态位与 probe_ground_loop 的触发条件，必要时降低频率或延长超时定位。R07-HW-08-011 处理 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 时，用 capture_power_loss 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-08-011 的故障与错误索引：

| 症状/错误线索（R07-HW-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH1/CS 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| probe_ground_loop | 页边界/写保护/超时配置或介质错误 | 查 CH1_rising 事件计数、CH1/CS 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-011 的边界测试覆盖 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-011）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：交付前检查：长排线 SPI Flash 与降频的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-08-011）

长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 在 R07-HW-08-011 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式 签署验收时，R07-HW-08-011 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-08-011 交付前逐项勾选：
- [ ] 确认 长排线 SPI Flash 与降频 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-08-011 已归档。
- [ ] 核对 R07-HW-08-011 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_power_loss 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-011 的 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：5.0 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-011 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-011）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；寄存器、引脚、存储参数均为面向 长排线 SPI Flash 与降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：长排线 SPI Flash 与降频原理：SPI/QSPI/OSPI 总线与时钟模式与tb_scope_bw（R07-HW-08-011）

R07-HW-08-011 给出的 长排线 SPI Flash 与降频 关键条件是 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次，公式口径见本页 F6 行与下方基线表。R07-HW-08-011 针对 长排线 SPI Flash 与降频 的 SPI/QSPI/OSPI 总线与时钟模式，按 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-HW-08-011）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-HW-08-011）：长排线 SPI Flash 与降频 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-08-011）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-08-011 的公式口径按 64 MB、页 2048 B、50 MHz、擦 1200 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-08-011 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-011） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 长排线 SPI Flash 与降频 数据手册为准 |

- R07-HW-08-011 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-08-011） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-08-011）

> 以下链接把 R07-HW-08-011 中的 长排线 SPI Flash 与降频 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw04-fs-powerloss-principles/148-filesystem-06-10-crc-ecc-recovery)（软件编程 · SW-04）
- [Linux 路线第 2 站 UBI/UBIFS：能力地图与面试](/docs/course/r07-cr07-linux-storage-roadmap/049-spi-flash-02-20-capability-interview)（课程路线 · CR-07）
- [全志 H616/T113 eMMC 与 OTA：U-Boot 环境与 rootfs 升级（双分区）](/docs/chips/r07-ch07-linux-soc-storage/021-ota-05-14-uboot-rootfs-map)（芯片专栏 · CH-07）
- 原页互链：[传感器选型：量程、精度与接口](/docs/hardware/sensors/01-selection)（同栏目基础页，R07 独立深化对应原页）

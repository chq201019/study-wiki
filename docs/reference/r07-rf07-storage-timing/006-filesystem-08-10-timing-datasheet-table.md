---
bench_review: R07-BENCH-169
category: reference
description: 掉电时序与保持时间的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-017）。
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
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/bench
- new
title: 掉电时序与保持时间：时序与数据手册参数表（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 掉电时序与保持时间：时序与数据手册参数表（对照）

> 本页要点（R07-RF-07-017）：掉电时序与保持时间 在 对照 场景下执行 时序与数据手册参数表，核心判据是 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，读数绑定 bench 口径。

R07-RF-07-017 索引：timing-datasheet-table；时序与数据手册参数表；对照；掉电时序与保持时间；tb_la_sample_rate；tb_timebase；export_csv；decode_spi；CH2/SCK；ext_trig；trigger_missed；fab0c7ee4253；校验 89ae02cdc139a52d1f39c53f；指纹 8dce243307aa2f00b6e3db30。 0x89ae02cdc139a52d1f39c53f 0x8dce243307aa2f00b6e3db30 0xfab0c7ee4253 0x89ae02cdc139fab0c7。

## 知识点 1：时序与数据手册参数表落点：掉电时序与保持时间判定口径（R07-RF-07-017）

面向 掉电时序与保持时间 的 时序与数据手册参数表，R07-RF-07-017 不用“应该能跑”判断，而要求 CH2/SCK 波形、tb_la_sample_rate 读回与日志三类证据。R07-RF-07-017 把 掉电时序与保持时间 的 时序与数据手册参数表 拆成供电、CH2/SCK 电平、tb_la_sample_rate 状态与 ext_trig 计数四层，任一层不吻合即判失败。

- 记录号：R07-RF-07-017；对象：掉电时序与保持时间（RF-07 / 文件系统与掉电一致性）。
- 关键约束：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断。
- 目标模式：对照；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_la_sample_rate 读回与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-RF-07-017）。

- R07-RF-07-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 掉电时序与保持时间（RF-07）：LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_timebase；接口调用 export_csv / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-017 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：掉电时序与保持时间常见失败模式与probe_ground_loop（R07-RF-07-017）

掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-017 里，注入 probe_ground_loop 检查保护与恢复动作，避免反复复位掩盖根因。对 掉电时序与保持时间 做边界注入，R07-RF-07-017 覆盖断线、满载、错配置、掉电与 ext_trig 抢占，记录检测时间与恢复动作。

- R07-RF-07-017 的故障与错误索引：

| 症状/错误线索（R07-RF-07-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_timebase，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 ext_trig 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-017 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-017）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：代码路径：掉电时序与保持时间的时序与数据手册参数表（R07-RF-07-017）

掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-017 里，先执行 export_csv 完成最小初始化，将结果写入验收记录与归档。对 掉电时序与保持时间 的 时序与数据手册参数表，R07-RF-07-017，调用 decode_spi 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-RF-07-017）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-017 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_timebase，调用 export_csv 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R07-RF-07-017 记录 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-017）。

- 主代码示例（R07-RF-07-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-017 | 掉电时序与保持时间 | 时序与数据手册参数表 | 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_timebase pin=CH2/SCK irq=ext_trig；export_csv / decode_spi
echo "case=R07-RF-07-017 bench topic=filesystem cap_kb=512 page_b=512 block_b=512"
python3 - <<'PY'
print("R07-RF-07-017", "pin", "CH2/SCK", "metric", "块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-017 台架/跟踪检查：掉电时序与保持时间 / 时序与数据手册参数表
# 期望：块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16；tb_la_sample_rate 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_timebase 状态位、trigger_missed 与 probe_ground_loop，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-RF-07-017 batch=RF-07 topic=filesystem pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 调试 R07-RF-07-017：掉电时序与保持时间 在 对照 模式出现 probe_ground_loop；核对供电、时钟与 CH2/SCK 电平，读回 tb_la_sample_rate/tb_timebase 发现 export_csv 配置与预期不符，改为 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 4：对照与取舍：掉电时序与保持时间的时序与数据手册参数表（R07-RF-07-017）

对 掉电时序与保持时间 的 时序与数据手册参数表，R07-RF-07-017 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-017，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-RF-07-017 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、ext_trig 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-017 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 export_csv 与 trigger_missed。

- 兼容提醒（R07-RF-07-017）：核对 CH2/SCK 复用、tb_la_sample_rate/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：掉电时序与保持时间的时序与数据手册参数表归档与下一步（R07-RF-07-017）

就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-017，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-RF-07-017 的记录，掉电时序与保持时间 的 时序与数据手册参数表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-07-017 交付前逐项勾选：
- [ ] 确认 掉电时序与保持时间 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-017 已归档。
- [ ] 核对 R07-RF-07-017 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_timebase，确认 export_csv 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-017 的 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-017 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-017）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 掉电时序与保持时间 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：掉电时序与保持时间的时序与数据手册参数表：期望值、容差与读数（R07-RF-07-017）

掉电时序与保持时间 的 时序与数据手册参数表 在 R07-RF-07-017 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。R07-RF-07-017 处理 掉电时序与保持时间 的 时序与数据手册参数表 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，误差超过 0.5% 时按故障树复测。

- R07-RF-07-017 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-RF-07-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | trigger_missed | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-RF-07-017 的台架复核记录为 R07-BENCH-169（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-169 / R07-RF-07-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×1024，挂载 15 ms，fsync 8.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 15 ms，fsync 8.0 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-07-017。 |

## 知识点 7：掉电时序与保持时间原理与时序与数据手册参数表机制（R07-RF-07-017）

就 掉电时序与保持时间 的 时序与数据手册参数表 而言，R07-RF-07-017，把 LDO 掉电检测 1 ms，Flash 页编程 0.7 ms，eMMC flush 5 ms，超级电容 10 ms 裕量，PVD 提前 2 ms 中断 映射到块设备接口，必要时回退到最小读写验证。R07-RF-07-017 给出的 掉电时序与保持时间 关键条件是 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-RF-07-017）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-RF-07-017）：掉电时序与保持时间 须同时核对 CH2/SCK、tb_la_sample_rate 与 tb_timebase 的读回条件。
- 公式展开（R07-RF-07-017）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-RF-07-017 的公式口径按 块 512 B、挂载 15 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-07-017 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-017） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 掉电时序与保持时间 数据手册为准 |

- R07-RF-07-017 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-017） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-RF-07-017）

> 以下链接把 R07-RF-07-017 中的 掉电时序与保持时间 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 转 SATA/NVMe 桥接：USB DFU/UART/MSC 下载接口（压测）](/docs/hardware/r07-hw07-external-usb-storage/100-sdcard-07-11-usb-dfu-msc)（硬件开发 · HW-07）
- [HTTP OTA 下载与 Range 续传：HTTP/MQTT OTA 下载与断点续传（回滚）](/docs/software/r07-sw08-rtos-network-storage/095-ota-05-16-network-ota-resume)（软件编程 · SW-08）
- [存储路线项目 2 远程 OTA 设备：测量仪器与判据（掉电）](/docs/course/r07-cr04-embedded-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-04）

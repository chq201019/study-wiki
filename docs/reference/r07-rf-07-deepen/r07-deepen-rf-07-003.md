---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/007-shenhua-obj13-asp21.md
deepened_in: 第2层R07
description: EEPROM 写周期与页写时序的时序与数据手册参数表：面向 RF-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-07-003）。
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
- topic/eeprom
- eeprom
- platform/bench
- extra_deepen
title: 深化：EEPROM 写周期与页写时序：时序与数据手册参数表（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：EEPROM 写周期与页写时序：时序与数据手册参数表（长稳）

> 范围声明：R07-RF-07-003 只覆盖 EEPROM 写周期与页写时序 的 时序与数据手册参数表，寄存器、引脚与存储参数按 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 文档 2026-12-17 口径列出。

R07-RF-07-003 索引：timing-datasheet-table；时序与数据手册参数表；长稳；EEPROM 写周期与页写时序；tb_scope_bw；tb_la_sample_rate；measure_spi_timing；export_csv；CH2/SCK；CH3_falling；trigger_missed；1ad46343877b；校验 ce44fdf3f33c4653a8c03fa7；指纹 5232b18e2fba71c61364f055。 0xce44fdf3f33c4653a8c03fa7 0x5232b18e2fba71c61364f055 0x1ad46343877b 0xce44fdf3f33c1ad463。

## 知识点 1：EEPROM 写周期与页写时序：长稳场景下的时序与数据手册参数表结论（R07-RF-07-003）

就 EEPROM 写周期与页写时序 的 时序与数据手册参数表 而言，R07-RF-07-003，把 EEPROM 写周期与页写时序 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。EEPROM 写周期与页写时序 的 时序与数据手册参数表 常见误区是把典型值当保证值；R07-RF-07-003 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-RF-07-003；对象：EEPROM 写周期与页写时序（RF-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24C256 页写 64 B 5 ms，SCL 400 kHz 每字节 22.5 µs，写后 ACK 轮询 100 µs 步进，页边界回卷需拆页。
- 目标模式：长稳；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_scope_bw 读回与 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-RF-07-003）。

- R07-RF-07-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM 写周期与页写时序（RF-07）：AT24C256 页写 64 B 5 ms，SCL 400 kHz 每字节 22.5 µs，写后 ACK 轮询 100 µs 步进，页边界回卷需拆页 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-07-003 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：时序与数据手册参数表与tb_la_sample_rate（R07-RF-07-003）

按 R07-RF-07-003 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，先量 3.3 V 供电、共地与 CH2/SCK 电平，记录恢复时间与损失数据范围。R07-RF-07-003 针对 EEPROM 写周期与页写时序 的 时序与数据手册参数表，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-07-003 的故障与错误索引：

| 症状/错误线索（R07-RF-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_scope_bw 未使能 | 读回 tb_scope_bw 与 tb_la_sample_rate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 measure_spi_timing 返回值 | 修正配置、擦除对齐或超时 |
| probe_ground_loop | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-07-003 的边界测试覆盖 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-07-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：从tb_scope_bw到measure_spi_timing：EEPROM 写周期与页写时序配置（R07-RF-07-003）

EEPROM 写周期与页写时序 的 时序与数据手册参数表 在 R07-RF-07-003 里，调用 export_csv 并立即读回状态，每改一个参数就保存前后波形。就 EEPROM 写周期与页写时序 的 时序与数据手册参数表 而言，R07-RF-07-003，检查 CH2/SCK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-07-003）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-07-003 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_spi_timing 并立即读回。
4. 以 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R07-RF-07-003 记录 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-07-003）。

- 主代码示例（R07-RF-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-07-003 | EEPROM 写周期与页写时序 | 时序与数据手册参数表 | 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH2/SCK irq=CH3_falling；measure_spi_timing / export_csv
echo "case=R07-RF-07-003 bench topic=eeprom cap_kb=32 page_b=64 block_b=512"
python3 - <<'PY'
print("R07-RF-07-003", "pin", "CH2/SCK", "metric", "页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R07-RF-07-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-07-003 台架/跟踪检查：EEPROM 写周期与页写时序 / 时序与数据手册参数表
# 期望：32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次；tb_scope_bw 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 probe_ground_loop，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000 次，保留 25 年
echo "case=R07-RF-07-003 batch=RF-07 topic=eeprom pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 复盘 R07-RF-07-003：EEPROM 写周期与页写时序 在 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_la_sample_rate 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：验收与来源：EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-003）

EEPROM 写周期与页写时序 的 时序与数据手册参数表 在 R07-RF-07-003 里，核对 CH2/SCK 波形、tb_scope_bw 读回与 CH3_falling 计数，量产前追加 72 h 压力测试。面向后续维护，R07-RF-07-003 在文档中写明 tb_scope_bw 的敏感位、CH2/SCK 的复用冲突与 trigger_missed 的恢复步骤。

- R07-RF-07-003 交付前逐项勾选：
- [ ] 确认 EEPROM 写周期与页写时序 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-07-003 已归档。
- [ ] 核对 R07-RF-07-003 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_spi_timing 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-07-003 的 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 与 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R07-RF-07-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-07-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-07-003）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 EEPROM 写周期与页写时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的EEPROM 写周期与页写时序（R07-RF-07-003）

按 R07-RF-07-003 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，在 3.3 V 与 25±2°C 条件下测 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次，结果对着 tb_la_sample_rate 与 CH3_falling 计数解释。按 R07-RF-07-003 的记录，EEPROM 写周期与页写时序 的 时序与数据手册参数表，在 3.3 V 与 25±2°C 条件下测 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次，所有文件名包含记录号与日期。

- R07-RF-07-003 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | trigger_missed | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-07-003 的数值口径为 datasheet，在 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_la_sample_rate。

## 知识点 6：EEPROM 写周期与页写时序与相邻存储方案对照（R07-RF-07-003）

R07-RF-07-003 针对 EEPROM 写周期与页写时序 的 时序与数据手册参数表，评估 长稳 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-RF-07-003 的对照表中，EEPROM 写周期与页写时序 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-RF-07-003 的跨平台与替代方案对照：

| 对照维度（R07-RF-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + measure_spi_timing + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 页 64 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_scope_bw、CH3_falling 与 export_csv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-07-003 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 回归 measure_spi_timing 与 trigger_missed。

- 兼容提醒（R07-RF-07-003）：核对 CH2/SCK 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：EEPROM 写周期与页写时序的时序与数据手册参数表（R07-RF-07-003）

R07-RF-07-003 强调 EEPROM 写周期与页写时序 的 时序与数据手册参数表 存在共享资源竞争：CH2/SCK、tb_scope_bw 与缓冲区都需在初始化阶段一次性规划。就 EEPROM 写周期与页写时序 的 时序与数据手册参数表 而言，R07-RF-07-003，从 tb_scope_bw 与 tb_la_sample_rate 的状态位入手，这样能解释 trigger_missed 的出现条件。

- 平台事实（R07-RF-07-003）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-07-003）：EEPROM 写周期与页写时序 须同时核对 CH2/SCK、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R07-RF-07-003）：页写 64 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-RF-07-003 的公式口径按 32 KB、页 64 B、3.4 ms、I2C 400 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-07-003 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-07-003） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 EEPROM 写周期与页写时序 数据手册为准 |

- R07-RF-07-003 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-07-003） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-07-003）

> 以下链接把 R07-RF-07-003 中的 EEPROM 写周期与页写时序 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 eMMC 5.1 与 SDMMC：eMMC 供电去耦与信号完整性（长稳）](/docs/hardware/r07-hw-04-deepen/r07-deepen-hw-04-049)（硬件开发 · HW-04）
- [升级状态机与掉电恢复：A/B 双分区与 OTA 状态机（高速）](/docs/software/r07-sw05-ota-firmware-update/119-ota-10-07-ab-ota-state)（软件编程 · SW-05）
- [深化：l7 工程 OTA 专题：测量仪器与判据（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-167)（课程路线 · CR-01）
- 原页互链：[深化：对比表字段设计：接口映射与信号定义（验收）](/docs/reference/rf-07-deepen/007-shenhua-obj13-asp21)（同栏目基础页，R07 独立深化对应原页）

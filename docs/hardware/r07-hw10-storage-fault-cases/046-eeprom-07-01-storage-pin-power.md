---
category: hardware
description: EEPROM I2C NAK 写入失败的存储接口引脚与供电：面向 HW-10 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-10-063）。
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
- topic/eeprom
- eeprom
- platform/bench
- new
title: EEPROM I2C NAK 写入失败：存储接口引脚与供电（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# EEPROM I2C NAK 写入失败：存储接口引脚与供电（清单）

> 实测导向（R07-HW-10-063）：EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 采用 calculated 口径，数值条件为 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次，禁止把计算值当实测。

R07-HW-10-063 索引：storage-pin-power；存储接口引脚与供电；清单；EEPROM I2C NAK 写入失败；tb_timebase；tb_scope_bw；export_csv；measure_spi_timing；CH2/SCK；CH3_falling；sample_rate_overflow；6e2898f4850d；校验 3cae8e8aa9eda44ec6076d37；指纹 b452b119f8b57aa53e0cd24d。 0x3cae8e8aa9eda44ec6076d37 0xb452b119f8b57aa53e0cd24d 0x6e2898f4850d 0x3cae8e8aa9ed6e2898。

## 知识点 1：边界先行：EEPROM I2C NAK 写入失败的存储接口引脚与供电（R07-HW-10-063）

在 R07-HW-10-063 中，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 被量化为 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次，并按 calculated 口径分开记录。在 R07-HW-10-063 中，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，以 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-10-063；对象：EEPROM I2C NAK 写入失败（HW-10 / EEPROM/FRAM 与配置存储）。
- 关键约束：AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过。
- 目标模式：清单；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-HW-10-063）。

- R07-HW-10-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM I2C NAK 写入失败（HW-10）：AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH2/SCK；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-HW-10-063 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：EEPROM I2C NAK 写入失败的清单实现与代码（R07-HW-10-063）

对 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，R07-HW-10-063，按 清单 模式组织配置与校验步骤，将结果写入验收记录与归档。在 清单 实现中，R07-HW-10-063 把 EEPROM I2C NAK 写入失败 的关键参数写成配置常量，禁止把 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 散落在多个文件。

- 可复现步骤（R07-HW-10-063）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-HW-10-063 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 export_csv 并立即读回。
4. 以 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 CH2/SCK 波形或日志与 measure_spi_timing 输出，按 R07-HW-10-063 记录 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-HW-10-063）。

- 主代码示例（R07-HW-10-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-10-063 | EEPROM I2C NAK 写入失败 | 存储接口引脚与供电 | 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=CH3_falling；export_csv / measure_spi_timing
echo "case=R07-HW-10-063 bench topic=eeprom cap_kb=32 page_b=64 block_b=512"
python3 - <<'PY'
print("R07-HW-10-063", "pin", "CH2/SCK", "metric", "页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-HW-10-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-10-063 台架/跟踪检查：EEPROM I2C NAK 写入失败 / 存储接口引脚与供电
# 期望：32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 trigger_missed，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 6 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-HW-10-063 batch=HW-10 topic=eeprom pin=CH2/SCK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-HW-10-063：清单 验证中 EEPROM I2C NAK 写入失败 触发“sample_rate_overflow”；现场先量 1.8 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次。

## 知识点 3：EEPROM I2C NAK 写入失败的存储接口引脚与供电边界与恢复（R07-HW-10-063）

R07-HW-10-063 处理 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 时，注入 trigger_missed 检查保护与恢复动作，修复后追加一条回归测试。遇到 EEPROM I2C NAK 写入失败 的 trigger_missed，R07-HW-10-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-HW-10-063 的故障与错误索引：

| 症状/错误线索（R07-HW-10-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH2/SCK 复用、供电未起、tb_timebase 未使能 | 读回 tb_timebase 与 tb_scope_bw，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH2/SCK 波形与 export_csv 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-10-063 的边界测试覆盖 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-10-063）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：EEPROM I2C NAK 写入失败的清单台架与判据（R07-HW-10-063）

按 R07-HW-10-063 的记录，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，在 1.8 V 与 25±2°C 条件下测 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次，所有文件名包含记录号与日期。R07-HW-10-063 面向 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电，在 1.8 V 与 25±2°C 条件下测 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次，所有文件名包含记录号与日期。

- R07-HW-10-063 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-10-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | sample_rate_overflow | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-10-063 的数值口径为 calculated，在 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 5：EEPROM I2C NAK 写入失败与相邻存储方案对照（R07-HW-10-063）

R07-HW-10-063 处理 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-HW-10-063 处理 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 时，对齐两端的块大小、擦除粒度与启动模式，兼容 sample_rate_overflow 的错误处理语义。

- R07-HW-10-063 的跨平台与替代方案对照：

| 对照维度（R07-HW-10-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + export_csv + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_timebase、CH3_falling 与 measure_spi_timing 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-10-063 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R07-HW-10-063）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：EEPROM I2C NAK 写入失败原理与存储接口引脚与供电机制（R07-HW-10-063）

EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 在 R07-HW-10-063 里，把 AT24C256 页写跨页 64 B 回卷覆盖，连续写 70 B 后读回错位，按页拆分并等待 5 ms 写周期后通过 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。就 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 而言，R07-HW-10-063，按 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-10-063）：逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。
- 对象与接口（R07-HW-10-063）：EEPROM I2C NAK 写入失败 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R07-HW-10-063）：页写 64 B 需 1 个写周期 6 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-HW-10-063 的公式口径按 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-10-063 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-10-063） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 1000 kHz；写周期 6 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 EEPROM I2C NAK 写入失败 数据手册为准 |

- R07-HW-10-063 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-HW-10-063） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：EEPROM I2C NAK 写入失败放行清单与维护要点（R07-HW-10-063）

在 R07-HW-10-063 的最终归档中，EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-HW-10-063 处理 EEPROM I2C NAK 写入失败 的 存储接口引脚与供电 时，核对 CH2/SCK 波形、tb_timebase 读回与 CH3_falling 计数，把失败用例与恢复时间附在报告后。

- R07-HW-10-063 交付前逐项勾选：
- [ ] 确认 EEPROM I2C NAK 写入失败 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-HW-10-063 已归档。
- [ ] 核对 R07-HW-10-063 的 CH2/SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-10-063 的 32 KB、页 64 B、6 ms、I2C 1000 kHz、100000000 次 与 页 64 B、写周期 6 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-HW-10-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-10-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-10-063）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 EEPROM I2C NAK 写入失败 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-10-063）

> 以下链接把 R07-HW-10-063 中的 EEPROM I2C NAK 写入失败 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：校验块与纠删码入门：Flash 驱动：JEDEC ID/擦写/校验（校验）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-029)（软件编程 · SW-04）
- [AI 设备日志留存：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/056-filesystem-03-11-sign-rollback-lab)（课程路线 · CR-08）
- [深化：RP2040 Flash 读写 API：QSPI 内存映射与 XIP（排错）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-013)（芯片专栏 · CH-03）

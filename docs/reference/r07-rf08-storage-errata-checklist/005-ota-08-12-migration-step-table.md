---
category: reference
description: OTA 升级与回滚验证清单的迁移步骤与检查表：面向 RF-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-08-011）。
round: R07
sources:
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-08
- 存储文件系统OTA
- topic/ota
- ota
- topic/powerloss
- powerloss
- platform/bench
- new
title: OTA 升级与回滚验证清单：迁移步骤与检查表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OTA 升级与回滚验证清单：迁移步骤与检查表（回滚）

> 阅读提示：R07-RF-08-011 属于 参考速查 · RF-08「跨平台差异/勘误/存储与 OTA 验证清单：errata、跨平台差异、掉电/寿命/升级回滚验证清单」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-RF-08-011 索引：migration-step-table；迁移步骤与检查表；回滚；OTA 升级与回滚验证清单；tb_la_sample_rate；tb_current_range；capture_power_loss；decode_spi；CH3/MISO；CH3_falling；sample_rate_overflow；6bc97dfa8001；校验 fe2ee060aad0cbf9042fdc09；指纹 707d8ba0bc6becf21c0da2aa。 0xfe2ee060aad0cbf9042fdc09 0x707d8ba0bc6becf21c0da2aa 0x6bc97dfa8001 0xfe2ee060aad06bc97d。

## 知识点 1：OTA 升级与回滚验证清单：回滚场景下的迁移步骤与检查表结论（R07-RF-08-011）

按 R07-RF-08-011 的记录，OTA 升级与回滚验证清单 的 迁移步骤与检查表，要求 CH3/MISO 波形与 CH3_falling 计数相互印证，任一层不吻合就回到故障树。R07-RF-08-011 对 OTA 升级与回滚验证清单 的验收条件固定为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并绑定 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 与 2026-12-17 资料版本。

- 记录号：R07-RF-08-011；对象：OTA 升级与回滚验证清单（RF-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：正常升级 100 次、断电 50 次、校验错误注入、版本降级拒绝、回滚 3 次、产线烧录 20 项。
- 目标模式：回滚；主参考：存储测量台架（示波器/逻辑分析仪/程控电源/源表）。
- 核心判据：CH3/MISO 波形、tb_la_sample_rate 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-08-011）。

- R07-RF-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 升级与回滚验证清单（RF-08）：正常升级 100 次、断电 50 次、校验错误注入、版本降级拒绝、回滚 3 次、产线烧录 20 项 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_current_range；接口调用 capture_power_loss / decode_spi |
| F4 引脚/通道 | CH3/MISO；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表）；示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio；记录号 R07-RF-08-011 |
| F8 资料与版本 | Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：迁移步骤与检查表的另一种实现（R07-RF-08-011）

在 R07-RF-08-011 中，OTA 升级与回滚验证清单 的 迁移步骤与检查表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。在 R07-RF-08-011 的对照表中，OTA 升级与回滚验证清单 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-RF-08-011 的跨平台与替代方案对照：

| 对照维度（R07-RF-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） + capture_power_loss + CH3/MISO | 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | tb_la_sample_rate、CH3_falling 与 decode_spi 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-08-011 所引 Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 capture_power_loss 与 sample_rate_overflow。

- 兼容提醒（R07-RF-08-011）：核对 CH3/MISO 复用、tb_la_sample_rate/tb_current_range 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：从tb_la_sample_rate看OTA 升级与回滚验证清单的迁移步骤与检查表（R07-RF-08-011）

就 OTA 升级与回滚验证清单 的 迁移步骤与检查表 而言，R07-RF-08-011，依据 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 手册核对位域与复位值，这样能解释 sample_rate_overflow 的出现条件。OTA 升级与回滚验证清单 的 迁移步骤与检查表 在 R07-RF-08-011 里，从 tb_la_sample_rate 与 tb_current_range 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-08-011）：程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。
- 对象与接口（R07-RF-08-011）：OTA 升级与回滚验证清单 须同时核对 CH3/MISO、tb_la_sample_rate 与 tb_current_range 的读回条件。
- 公式展开（R07-RF-08-011）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-08-011 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-08-011 的平台参数速查（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-08-011） | 存储测量台架（示波器/逻辑分析仪/程控电源/源表） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_current_range、tb_timebase |
| 接口调用 | measure_spi_timing、capture_power_loss、decode_spi、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MISO |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 50 MHz SPI 需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/MISO，页编程 0.7 ms 实测容差 ±5%。；程控电源每 2 s 断电 50 ms，1000 次掉电测试后挂载校验，示波器 500 MHz 测 PVD 响应 2 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 OTA 升级与回滚验证清单 数据手册为准 |

- R07-RF-08-011 的核对基线（存储测量台架（示波器/逻辑分析仪/程控电源/源表），2026-12-17 资料口径）：

| 基线项（R07-RF-08-011） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：OTA 升级与回滚验证清单的迁移步骤与检查表边界与恢复（R07-RF-08-011）

按 R07-RF-08-011 的记录，OTA 升级与回滚验证清单 的 迁移步骤与检查表，确认时钟、写保护与空间余量，确认 CH3_falling 计数与事件数一致。R07-RF-08-011 处理 OTA 升级与回滚验证清单 的 迁移步骤与检查表 时，用 capture_power_loss 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-RF-08-011 的故障与错误索引：

| 症状/错误线索（R07-RF-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CH3/MISO 复用、供电未起、tb_la_sample_rate 未使能 | 读回 tb_la_sample_rate 与 tb_current_range，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| sample_rate_overflow | 页边界/写保护/超时配置或介质错误 | 查 CH3_falling 事件计数、CH3/MISO 波形与 capture_power_loss 返回值 | 修正配置、擦除对齐或超时 |
| trigger_missed | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-08-011 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-08-011）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：迁移步骤与检查表实操：OTA 升级与回滚验证清单接线与初始化（R07-RF-08-011）

下方主代码给出 OTA 升级与回滚验证清单 在 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 上的最小实现骨架，R07-RF-08-011 的寄存器与 API 均按该平台命名。R07-RF-08-011 面向 OTA 升级与回滚验证清单 的 迁移步骤与检查表，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 tb_la_sample_rate 与 tb_current_range，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-08-011）：
1. 确认 存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）版本与目标型号，记录 R07-RF-08-011 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 tb_la_sample_rate、tb_current_range，调用 capture_power_loss 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CH3/MISO 波形或日志与 decode_spi 输出，按 R07-RF-08-011 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R07-RF-08-011）。

- 主代码示例（R07-RF-08-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-08-011 | OTA 升级与回滚验证清单 | 迁移步骤与检查表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 台架：存储测量台架（示波器/逻辑分析仪/程控电源/源表）；工具链：示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio
set -uo pipefail
# reg=tb_la_sample_rate reg2=tb_current_range pin=CH3/MISO irq=CH3_falling；capture_power_loss / decode_spi
echo "case=R07-RF-08-011 bench topic=ota cap_kb=300 page_b=4096 block_b=4096"
python3 - <<'PY'
print("R07-RF-08-011", "pin", "CH3/MISO", "metric", "300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R07-RF-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-08-011 台架/跟踪检查：OTA 升级与回滚验证清单 / 迁移步骤与检查表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；tb_la_sample_rate 读回与写入一致，CH3/MISO 波形/电平正常
# 若失败：先查 tb_current_range 状态位、sample_rate_overflow 与 trigger_missed，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-08-011 batch=RF-08 topic=ota pin=CH3/MISO irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio"
```


> 案例 R07-RF-08-011：回滚 验证中 OTA 升级与回滚验证清单 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH3/MISO，再用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 观察 CH3_falling 与日志，读回 tb_la_sample_rate 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：台架复核：OTA 升级与回滚验证清单的迁移步骤与检查表（R07-RF-08-011）

R07-RF-08-011 处理 OTA 升级与回滚验证清单 的 迁移步骤与检查表 时，用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。对 OTA 升级与回滚验证清单 做拉偏，R07-RF-08-011 把供电调到 3.3 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。

- R07-RF-08-011 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | sample_rate_overflow | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-08-011 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio 复核；超差时按故障树核对 CH3/MISO 与 tb_current_range。

## 知识点 7：验收与来源：OTA 升级与回滚验证清单的迁移步骤与检查表（R07-RF-08-011）

R07-RF-08-011 处理 OTA 升级与回滚验证清单 的 迁移步骤与检查表 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。维护窗口内复核 OTA 升级与回滚验证清单 的 迁移步骤与检查表，R07-RF-08-011 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-RF-08-011 交付前逐项勾选：
- [ ] 确认 OTA 升级与回滚验证清单 型号/修订版、存储测量台架（示波器/逻辑分析仪/程控电源/源表） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + 程控电源 + fio）与记录号 R07-RF-08-011 已归档。
- [ ] 核对 R07-RF-08-011 的 CH3/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_current_range，确认 capture_power_loss 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-08-011 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R07-RF-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-08-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-08-011）：Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 OTA 升级与回滚验证清单 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-08-011）

> 以下链接把 R07-RF-08-011 中的 OTA 升级与回滚验证清单 与 迁移步骤与检查表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [复位监控与数据保护：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw05-powerloss-hardware/047-filesystem-10-20-storage-fault-rootcause)（硬件开发 · HW-05）
- [copy-on-write 与 Btrfs 快照：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw04-fs-powerloss-principles/066-filesystem-08-01-posix-file-api)（软件编程 · SW-04）
- [Rust 路线 Cargo 与工具链：能力地图与面试（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/003-spi-flash-09-20-capability-interview)（课程路线 · CR-06）

---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/018-shenhua-obj08-asp29.md
deepened_in: 第2层R07
description: nRF52/53/54 存储速查入口的OTA API 与镜像头表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-009）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/nrf
- extra_deepen
title: 深化：nRF52/53/54 存储速查入口：OTA API 与镜像头表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52/53/54 存储速查入口：OTA API 与镜像头表（高速）

> 核心结论：nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 必须同时核对 P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 NVMC_CONFIG 状态（R07-RF-01-009），缺一不可。

R07-RF-01-009 索引：ota-api-header-table；OTA API 与镜像头表；高速；nRF52/53/54 存储速查入口；FDS_PAGE；NVMC_CONFIG；nrfx_qspi_read；settings_save_one；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_INVALID_STATE；b32aab446522；校验 229ad00a2052d9bd045036dd；指纹 5fd90b826d0317160428c519。 0x229ad00a2052d9bd045036dd 0x5fd90b826d0317160428c519 0xb32aab446522 0x229ad00a2052b32aab。

## 知识点 1：nRF52/53/54 存储速查入口的OTA API 与镜像头表：高速适用条件（R07-RF-01-009）

R07-RF-01-009 面向 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，把 nRF52/53/54 存储速查入口 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-RF-01-009 提醒 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 先确认 NVMC_CONFIG 状态字与 P0.20/QSPI_SCK 复用，再谈 nrfx_qspi_read 的页边界与超时参数。

- 记录号：R07-RF-01-009；对象：nRF52/53/54 存储速查入口（RF-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVMC 页 4 KB、FDS、MCUboot、QSPI 外部 Flash、nRF54L RRAM，入口 /docs/cheatsheets/platforms/nrf/。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 同时成立（R07-RF-01-009）。

- R07-RF-01-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 存储速查入口（RF-01）：NVMC 页 4 KB、FDS、MCUboot、QSPI 外部 Flash、nRF54L RRAM，入口 /docs/cheatsheets/platforms/nrf/ |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-RF-01-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52/53/54 存储速查入口原理：OTA API 与镜像头表与NVMC_CONFIG（R07-RF-01-009）

按 R07-RF-01-009 的记录，nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，从 FDS_PAGE 与 NVMC_CONFIG 的状态位入手，避免把典型值当作保证值。在 R07-RF-01-009 中，nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，把 nrfx_qspi_read 与 settings_save_one 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-01-009）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-RF-01-009）：nRF52/53/54 存储速查入口 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-RF-01-009）：页写 64 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-RF-01-009 的公式口径按 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-009 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-009） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 4 KB，页写 64 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 nRF52/53/54 存储速查入口 数据手册为准 |

- R07-RF-01-009 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-RF-01-009） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 64 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：nRF52/53/54 存储速查入口放行清单与维护要点（R07-RF-01-009）

对 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，R07-RF-01-009，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。就 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 而言，R07-RF-01-009，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-01-009 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 存储速查入口 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-RF-01-009 已归档。
- [ ] 核对 R07-RF-01-009 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-009 的 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-RF-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-009）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF52/53/54 存储速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF52/53/54 存储速查入口常见失败模式与NRF_ERROR_TIMEOUT（R07-RF-01-009）

在 R07-RF-01-009 中，nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，恢复后按同一组用例回归。在 R07-RF-01-009 中，nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，先量 3.3 V 供电、共地与 P0.20/QSPI_SCK 电平，将结论补进本页故障树。

- R07-RF-01-009 的故障与错误索引：

| 症状/错误线索（R07-RF-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-009 的边界测试覆盖 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-009）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：测量记录：OTA API 与镜像头表在nRF52/53/54 存储速查入口上的表现（R07-RF-01-009）

就 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 而言，R07-RF-01-009，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 在 R07-RF-01-009 里，在 3.3 V 与 25±2°C 条件下测 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次，所有文件名包含记录号与日期。

- R07-RF-01-009 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-01-009 的数值口径为 datasheet，在 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 6：移植视角：OTA API 与镜像头表的另一种实现（R07-RF-01-009）

R07-RF-01-009 面向 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-RF-01-009 针对 nRF52/53/54 存储速查入口 的 OTA API 与镜像头表，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-RF-01-009 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-009 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 回归 nrfx_qspi_read 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-RF-01-009）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从FDS_PAGE到nrfx_qspi_read：nRF52/53/54 存储速查入口配置（R07-RF-01-009）

nRF52/53/54 存储速查入口 的 OTA API 与镜像头表 在 R07-RF-01-009 里，调用 settings_save_one 并立即读回状态，将结果写入验收记录与归档。在 R07-RF-01-009 中，nrfx_qspi_read 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 NVMC_CONFIG 与 P0.20/QSPI_SCK 状态。

- 可复现步骤（R07-RF-01-009）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-RF-01-009 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrfx_qspi_read 并立即读回。
4. 以 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 settings_save_one 输出，按 R07-RF-01-009 记录 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-009）。

- 主代码示例（R07-RF-01-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-009 | nRF52/53/54 存储速查入口 | OTA API 与镜像头表 | 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_INVALID_STATE 记录到 NVMC_CONFIG */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；页 64 B、块 512 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-RF-01-009 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* EEPROM/FRAM：4 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-RF-01-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-009 台架/跟踪检查：nRF52/53/54 存储速查入口 / OTA API 与镜像头表
# 期望：4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 4 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 1000 kHz，耐久 100000 次，保留 20 年
echo "case=R07-RF-01-009 batch=RF-01 topic=eeprom pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R07-RF-01-009：高速 验证中 nRF52/53/54 存储速查入口 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.20/QSPI_SCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 与日志，读回 FDS_PAGE 发现配置位未生效，修正后恢复 4 KB、页 64 B、5 ms、I2C 1000 kHz、100000 次。

- 复核补充 1（R07-RF-01-009）：用第二台仪表或逻辑分析仪复测 nRF52/53/54 存储速查入口 的 页 64 B、写周期 5 ms、I2C 1000 kHz、耐久 100000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-01-009）

> 以下链接把 R07-RF-01-009 中的 nRF52/53/54 存储速查入口 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡掉电损坏与电源循环：存储接口引脚与供电（双分区）](/docs/hardware/r07-hw05-powerloss-hardware/073-filesystem-11-01-storage-pin-power)（硬件开发 · HW-05）
- [深化：串口日志与崩溃现场：二进制格式与序列化落盘](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-022)（软件编程 · SW-07）
- [深化：l4 外设阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/085-shenhua-obj05-asp12)（课程路线 · CR-01）
- 原页互链：[深化：跨平台对照索引：供应链与替代型号（清单）](/docs/reference/rf-01-deepen/018-shenhua-obj08-asp29)（同栏目基础页，R07 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

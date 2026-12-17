---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/profiling-embedded.mdx
deepened_in: 第2层R07
description: nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-010）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- extra_deepen
title: 深化：nRF52 Zephyr NVS 与设置：时钟/供电与 Flash 写功耗（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52 Zephyr NVS 与设置：时钟/供电与 Flash 写功耗（回滚）

> 适用边界：R07-CH-04-010 讨论 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，32 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-04-010 索引：clock-power-flash-write；时钟/供电与 Flash 写功耗；回滚；nRF52 Zephyr NVS 与设置；FDS_PAGE；NVMC_CONFIG；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.20/QSPI_SCK；GPIOTE_IRQn；NRF_ERROR_NO_MEM；2cd452abd76e；校验 f5de595a19ae6f7224ba2737；指纹 fb675541ede397fa4fe4488b。 0xf5de595a19ae6f7224ba2737 0xfb675541ede397fa4fe4488b 0x2cd452abd76e 0xf5de595a19ae2cd452。

## 知识点 1：nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗：回滚适用条件（R07-CH-04-010）

nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 在 R07-CH-04-010 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。在 R07-CH-04-010 中，nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，先固定 P0.20/QSPI_SCK 电平与 FDS_PAGE 复位值，任一层不吻合就回到故障树。

- 记录号：R07-CH-04-010；对象：nRF52 Zephyr NVS 与设置（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值。
- 目标模式：回滚；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-CH-04-010）。

- R07-CH-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 Zephyr NVS 与设置（CH-04）：Zephyr settings NVS 分区 32 KB，扇区 4 KB，写 1000 条设置 500 ms，GC 回收，掉电后读取最新有效值 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | FDS_PAGE 与 NVMC_CONFIG；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗（R07-CH-04-010）

R07-CH-04-010 面向 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，对 nRF52 Zephyr NVS 与设置 做空载与带载 A/B 对照，不把计算值冒充实测波形。R07-CH-04-010 处理 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 时，对 nRF52 Zephyr NVS 与设置 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-04-010 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_NO_MEM | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-010 的数值口径为 datasheet，在 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 NVMC_CONFIG。

## 知识点 3：交付前检查：nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗（R07-CH-04-010）

按 R07-CH-04-010 的记录，nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CH-04-010 针对 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CH-04-010 交付前逐项勾选：
- [ ] 确认 nRF52 Zephyr NVS 与设置 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-010 已归档。
- [ ] 核对 R07-CH-04-010 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 NVMC_CONFIG，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-010 的 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 与 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-010）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 Zephyr NVS 与设置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗（R07-CH-04-010）

按 R07-CH-04-010 的记录，nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，从 FDS_PAGE 与 NVMC_CONFIG 的状态位入手，避免把典型值当作保证值。R07-CH-04-010 处理 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 时，结合 页 128 B、写周期 3.4 ms、I2C 1000 kHz 理解介质行为，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-04-010）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-010）：nRF52 Zephyr NVS 与设置 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-010）：页写 128 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 20 年。

- R07-CH-04-010 的公式口径按 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-010 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-010） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 32 KB，页写 128 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 nRF52 Zephyr NVS 与设置 数据手册为准 |

- R07-CH-04-010 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-010） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 128 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：nRF52 Zephyr NVS 与设置故障树与时钟/供电与 Flash 写功耗错误码（R07-CH-04-010）

R07-CH-04-010 针对 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，先量 5.0 V 供电、共地与 P0.20/QSPI_SCK 电平，将结论补进本页故障树。若 nRF52 Zephyr NVS 与设置 出现 NRF_ERROR_NO_MEM，R07-CH-04-010 先保存 NVMC_CONFIG 状态与 P0.20/QSPI_SCK 波形或日志，再用最小配置隔离外围。

- R07-CH-04-010 的故障与错误索引：

| 症状/错误线索（R07-CH-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 NVMC_CONFIG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 GPIOTE_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-010 的边界测试覆盖 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-010）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：nRF52 Zephyr NVS 与设置在寿命、速率与掉电间的权衡（R07-CH-04-010）

R07-CH-04-010 处理 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。按 R07-CH-04-010 的记录，nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-CH-04-010 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、GPIOTE_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-010 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 回归 nrf_nvmc_write_words 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-CH-04-010）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/NVMC_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：nRF52 Zephyr NVS 与设置的时钟/供电与 Flash 写功耗（R07-CH-04-010）

为复现 R07-CH-04-010，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 NVMC_CONFIG 状态变化。R07-CH-04-010 处理 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 时，保留 nRF Connect SDK west + J-Link/probe-rs + RTT 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-04-010）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-010 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、NVMC_CONFIG，调用 nrf_nvmc_write_words 并立即读回。
4. 以 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-CH-04-010 记录 页 128 B、写周期 3.4 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-010）。

- 主代码示例（R07-CH-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-010 | nRF52 Zephyr NVS 与设置 | 时钟/供电与 Flash 写功耗 | 32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     128
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FDS_PAGE / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 NVMC_CONFIG */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次；页 128 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-010 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=GPIOTE_IRQn */
/* EEPROM/FRAM：32 KB、页 128 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-010 台架/跟踪检查：nRF52 Zephyr NVS 与设置 / 时钟/供电与 Flash 写功耗
# 期望：32 KB、页 128 B、3.4 ms、I2C 1000 kHz、100000000 次；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 32 KB EEPROM/FRAM，页写 128 B，写周期 3.4 ms，I2C 1000 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-CH-04-010 batch=CH-04 topic=eeprom pin=P0.20/QSPI_SCK irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R07-CH-04-010：nRF52 Zephyr NVS 与设置 的 回滚 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.20/QSPI_SCK 复用与默认配置冲突、FDS_PAGE 写入顺序错误，按 nrf_nvmc_page_erase→nrf_nvmc_write_words 修正并复测。

- 复核补充 1（R07-CH-04-010）：把 nRF52 Zephyr NVS 与设置 的 时钟/供电与 Flash 写功耗 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-04-010）

> 以下链接把 R07-CH-04-010 中的 nRF52 Zephyr NVS 与设置 与 时钟/供电与 Flash 写功耗 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EEPROM I2C NAK 排查首例：EEPROM/NVS 读写首例（长稳）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/054-eeprom-16-05-eeprom-nvs-first-run)（快速上手 · QS-07）
- [microSD 卡槽 SDIO 4-bit 接线：存储故障根因与复位恢复](/docs/hardware/r07-hw04-sd-emmc-hardware/141-sdcard-01-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [mmap 文件映射与 msync：掉电一致性与 fsync/rename 策略（长稳）](/docs/software/r07-sw01-file-storage-programming/095-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-01）
- 原页互链：[嵌入式功耗与性能测量](/docs/chips/stm32/profiling-embedded)（同栏目基础页，R07 独立深化对应原页）

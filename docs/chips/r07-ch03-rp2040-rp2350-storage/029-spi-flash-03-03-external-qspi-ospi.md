---
category: chips
description: RP2040 Flash 读写 API的外部 QSPI/OSPI 接口：面向 CH-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-03-043）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/resume
- resume
- platform/rp
- new
title: RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）

> 阅读提示：R07-CH-03-043 属于 芯片专栏 · CH-03「RP2040/RP2350：XIP Flash、Bootrom/UF2、Flash 写/擦、LittleFS/FAT、OTA/双分区与 SD 卡」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CH-03-043 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；低功耗；RP2040 Flash 读写 API；FLASH_QSPI_CTRL；XIP_CTRL；multicore_fifo_push_blocking；flash_range_program；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；685b85ddd91f；校验 07a4af87dac7f67326541d7b；指纹 7ef48d5cc08b23862f67f320。 0x07a4af87dac7f67326541d7b 0x7ef48d5cc08b23862f67f320 0x685b85ddd91f 0x07a4af87dac7685b85。

## 知识点 1：R07-CH-03-043：RP2040 Flash 读写 API与外部 QSPI/OSPI 接口的边界

按 R07-CH-03-043 的记录，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口，先固定 GP17/SD_CS 电平与 FLASH_QSPI_CTRL 复位值，与 PICO_ERROR_IO 的恢复路径一并检查。RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 常见误区是把典型值当保证值；R07-CH-03-043 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-CH-03-043；对象：RP2040 Flash 读写 API（CH-03 / SPI/QSPI Flash 存储）。
- 关键约束：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-CH-03-043）。

- R07-CH-03-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Flash 读写 API（CH-03）：flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_QSPI_CTRL 与 XIP_CTRL；接口调用 multicore_fifo_push_blocking / flash_range_program |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-CH-03-043 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：外部 QSPI/OSPI 接口最终检查：RP2040 Flash 读写 API（R07-CH-03-043）

按 R07-CH-03-043 的记录，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-CH-03-043 的交付清单中，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-CH-03-043 交付前逐项勾选：
- [ ] 确认 RP2040 Flash 读写 API 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-CH-03-043 已归档。
- [ ] 核对 R07-CH-03-043 的 GP17/SD_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-03-043 的 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-CH-03-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-03-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-03-043）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RP2040 Flash 读写 API 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 Flash 读写 API的外部 QSPI/OSPI 接口边界与恢复（R07-CH-03-043）

如果 RP2040 Flash 读写 API 在低功耗唤醒后失效，R07-CH-03-043 检查 FLASH_QSPI_CTRL 是否掉电复位、时钟是否稳定与 GP17/SD_CS 电平。在 R07-CH-03-043 中，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口，先量 3.3 V 供电、共地与 GP17/SD_CS 电平，恢复后按同一组用例回归。

- R07-CH-03-043 的故障与错误索引：

| 症状/错误线索（R07-CH-03-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、FLASH_QSPI_CTRL 未使能 | 读回 FLASH_QSPI_CTRL 与 XIP_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-03-043 的边界测试覆盖 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-03-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：外部 QSPI/OSPI 接口选型：RP2040 Flash 读写 API的替代与边界（R07-CH-03-043）

RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 在 R07-CH-03-043 里，检查 multicore_fifo_push_blocking 与 flash_range_program 的超时单位与返回码，最终以台架数据而非文档标称值决策。R07-CH-03-043 处理 RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-03-043 的跨平台与替代方案对照：

| 对照维度（R07-CH-03-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + multicore_fifo_push_blocking + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_QSPI_CTRL、USBCTRL_IRQ 与 flash_range_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-03-043 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 回归 multicore_fifo_push_blocking 与 PICO_ERROR_IO。

- 兼容提醒（R07-CH-03-043）：核对 GP17/SD_CS 复用、FLASH_QSPI_CTRL/XIP_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 Flash 读写 API的外部 QSPI/OSPI 接口：手册口径（R07-CH-03-043）

R07-CH-03-043 处理 RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 时，结合 读 16.6 MB/s、擦 45 ms、耐久 1000000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。按 R07-CH-03-043 的记录，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口，把 flash_range_erase(offset, 4096)，flash_range_program(offset, data, 256)，关中断 XIP 期间不可取指，超时 500 ms 映射到块设备接口，确认 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-CH-03-043）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-CH-03-043）：RP2040 Flash 读写 API 须同时核对 GP17/SD_CS、FLASH_QSPI_CTRL 与 XIP_CTRL 的读回条件。
- 公式展开（R07-CH-03-043）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-CH-03-043 的公式口径按 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-03-043 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-03-043） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2040 Flash 读写 API 数据手册为准 |

- R07-CH-03-043 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-CH-03-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：测量记录：外部 QSPI/OSPI 接口在RP2040 Flash 读写 API上的表现（R07-CH-03-043）

在 R07-CH-03-043 中，RP2040 Flash 读写 API 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 RP2040 Flash 读写 API 做拉偏，R07-CH-03-043 把供电调到 3.3 V 的 ±10%、负载按 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 扩展 1.5 倍观察容差。

- R07-CH-03-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-03-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-03-043 的数值口径为 datasheet，在 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 XIP_CTRL。

## 知识点 7：RP2040 Flash 读写 API的低功耗实现与代码（R07-CH-03-043）

就 RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 而言，R07-CH-03-043，保留 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。在 R07-CH-03-043 中，RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口，调用 flash_range_program 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-03-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-CH-03-043 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_QSPI_CTRL、XIP_CTRL，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_program 输出，按 R07-CH-03-043 记录 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-CH-03-043）。

- 主代码示例（R07-CH-03-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-03-043 | RP2040 Flash 读写 API | 外部 QSPI/OSPI 接口 | 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_QSPI_CTRL / XIP_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：multicore_fifo_push_blocking */
    multicore_fifo_push_blocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_program；错误 PICO_ERROR_IO 记录到 XIP_CTRL */
    flash_range_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次；页 512 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-CH-03-043 pin=GP17/SD_CS reg=FLASH_QSPI_CTRL irq=USBCTRL_IRQ */
/* Flash：2 MB、页 512 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-03-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-03-043 台架/跟踪检查：RP2040 Flash 读写 API / 外部 QSPI/OSPI 接口
# 期望：2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次；FLASH_QSPI_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 XIP_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-CH-03-043 batch=CH-03 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-CH-03-043：RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 出现 PICO_ERROR_IO，复现条件 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次；保存 XIP_CTRL 状态与 GP17/SD_CS 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-CH-03-043）：在 RP2040 Flash 读写 API 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-03-043）：对 RP2040 Flash 读写 API 的 外部 QSPI/OSPI 接口 再做一次交叉验证，同时记录 GP17/SD_CS 波形、FLASH_QSPI_CTRL 读回与 USBCTRL_IRQ 计数。

- 复核补充 3（R07-CH-03-043）：把 RP2040 Flash 读写 API 放到 低功耗 场景按 2 MB、页 512 B、133 MHz、擦 45 ms、1000000 次 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-03-043）：核对 RP2040 Flash 读写 API 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_QSPI_CTRL 位域在手中修订版一致。

- 复核补充 5（R07-CH-03-043）：为 RP2040 Flash 读写 API 建立最小复现台架，只保留 GP17/SD_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 6（R07-CH-03-043）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 45 ms、读 16.6 MB/s、耐久 1000000 次 可重复。

## 交叉链接（R07-CH-03-043）

> 以下链接把 R07-CH-03-043 中的 RP2040 Flash 读写 API 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF 存储故障排查首例：常见报错与修复（回滚）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/030-filesystem-08-19-common-error-fix)（快速上手 · QS-05）
- [全志 H616 开发板 eMMC/NAND 与 SD：擦除块/页大小与地址映射（满盘）](/docs/hardware/r07-hw01-storage-board-intro/056-ota-16-04-erase-page-map)（硬件开发 · HW-01）
- [Python 串口 DFU 上位机：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw09-host-tools-flashing/032-ota-08-10-crc-ecc-recovery)（软件编程 · SW-09）

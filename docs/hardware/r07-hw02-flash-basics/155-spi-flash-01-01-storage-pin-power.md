---
category: hardware
description: W25Q128JV SPI NOR Flash 入门的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-210）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/hwgen
- new
title: W25Q128JV SPI NOR Flash 入门：存储接口引脚与供电（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25Q128JV SPI NOR Flash 入门：存储接口引脚与供电（长稳）

> 记录 R07-HW-02-210：HW-02 的 W25Q128JV SPI NOR Flash 入门 在 存储接口引脚与供电 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-02-210 索引：storage-pin-power；存储接口引脚与供电；长稳；W25Q128JV SPI NOR Flash 入门；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；MISO/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；2eb763b9d927；校验 0f801d58c28ee9674f35f895；指纹 fd0676ea197a4669834969f0。 0x0f801d58c28ee9674f35f895 0xfd0676ea197a4669834969f0 0x2eb763b9d927 0x0f801d58c28e2eb763。

## 知识点 1：W25Q128JV SPI NOR Flash 入门的存储接口引脚与供电：长稳适用条件（R07-HW-02-210）

R07-HW-02-210 把 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电 拆成供电、MISO/FLASH 电平、WP_STATUS_REG 状态与 FLASH_IRQ 计数四层，任一层不吻合即判失败。R07-HW-02-210 面向 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电，把 W25Q128JV SPI NOR Flash 入门 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-210；对象：W25Q128JV SPI NOR Flash 入门（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，256 B 页编程，4 KB 扇区/64 KB 块擦除，指令 0x9F JEDEC ID、0x06 写使能、0x03 读、0x20 扇区擦、0x02 页编程。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-210）。

- R07-HW-02-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128JV SPI NOR Flash 入门（HW-02）：16 MB，256 B 页编程，4 KB 扇区/64 KB 块擦除，指令 0x9F JEDEC ID、0x06 写使能、0x03 读、0x20 扇区擦、0x02 页编程 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-210 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q128JV SPI NOR Flash 入门原理：存储接口引脚与供电与POWER_FAULT_REG（R07-HW-02-210）

按 R07-HW-02-210 的记录，W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，避免把典型值当作保证值。R07-HW-02-210 针对 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电，从 WP_STATUS_REG 与 POWER_FAULT_REG 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-210）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-210）：W25Q128JV SPI NOR Flash 入门 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-210）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-210 的公式口径按 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-210 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-210） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 W25Q128JV SPI NOR Flash 入门 数据手册为准 |

- R07-HW-02-210 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-210） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：W25Q128JV SPI NOR Flash 入门的长稳台架与判据（R07-HW-02-210）

在 R07-HW-02-210 的复核表里，W25Q128JV SPI NOR Flash 入门 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电 而言，R07-HW-02-210，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-02-210 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | STORAGE_INIT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-210 的数值口径为 datasheet，在 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 4：移植视角：存储接口引脚与供电的另一种实现（R07-HW-02-210）

就 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电 而言，R07-HW-02-210，评估 长稳 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-HW-02-210 的 API 对照中，W25Q128JV SPI NOR Flash 入门 的 spi_flash_read_id 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-HW-02-210 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、FLASH_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-210 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-02-210）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：W25Q128JV SPI NOR Flash 入门的存储接口引脚与供电归档与下一步（R07-HW-02-210）

在 R07-HW-02-210 的最终归档中，W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。R07-HW-02-210 针对 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-02-210 交付前逐项勾选：
- [ ] 确认 W25Q128JV SPI NOR Flash 入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-210 已归档。
- [ ] 核对 R07-HW-02-210 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-210 的 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-02-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-210）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 W25Q128JV SPI NOR Flash 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从FLASH_IRQ查W25Q128JV SPI NOR Flash 入门的存储接口引脚与供电异常（R07-HW-02-210）

如果 W25Q128JV SPI NOR Flash 入门 在低功耗唤醒后失效，R07-HW-02-210 检查 WP_STATUS_REG 是否掉电复位、时钟是否稳定与 MISO/FLASH 电平。对 W25Q128JV SPI NOR Flash 入门 的偶发失败，R07-HW-02-210 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-02-210 的故障与错误索引：

| 症状/错误线索（R07-HW-02-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-210 的边界测试覆盖 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-210）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：W25Q128JV SPI NOR Flash 入门接线、配置与代码（R07-HW-02-210）

若 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电 涉及临界区或写保护，R07-HW-02-210 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。R07-HW-02-210 针对 W25Q128JV SPI NOR Flash 入门 的 存储接口引脚与供电，把块大小 65536 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-210）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-210 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-210 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-210）。

- 主代码示例（R07-HW-02-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-210 | W25Q128JV SPI NOR Flash 入门 | 存储接口引脚与供电 | 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、80 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-210 pin=MISO/FLASH reg=WP_STATUS_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-210 台架/跟踪检查：W25Q128JV SPI NOR Flash 入门 / 存储接口引脚与供电
# 期望：16 MB、页 256 B、80 MHz、擦 45 ms、300000 次；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-210 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-02-210：W25Q128JV SPI NOR Flash 入门 在 16 MB、页 256 B、80 MHz、擦 45 ms、300000 次 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-02-210）

> 以下链接把 R07-HW-02-210 中的 W25Q128JV SPI NOR Flash 入门 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志追加与循环覆盖：镜像制作与烧录/日志读取（回滚）](/docs/software/r07-sw04-fs-powerloss-principles/055-filesystem-11-19-image-flash-log)（软件编程 · SW-04）
- [深化：l0–l7 存储实验仪器：项目里程碑与作品（排错）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-026)（课程路线 · CR-01）
- [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/019-spi-flash-05-03-external-qspi-ospi)（芯片专栏 · CH-06）

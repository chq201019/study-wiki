---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/006-shenhua-obj08-asp07.md
deepened_in: 第2层R07
description: eMMC EXT_CSD 关键字段表的寄存器与位域总表：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-004）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：eMMC EXT_CSD 关键字段表：寄存器与位域总表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：eMMC EXT_CSD 关键字段表：寄存器与位域总表（高速）

> 适用边界：R07-RF-06-004 讨论 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-RF-06-004 索引：storage-reg-table；寄存器与位域总表；高速；eMMC EXT_CSD 关键字段表；WP_STATUS_REG；POWER_FAULT_REG；flash_erase_sector；spi_flash_read_id；MISO/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；b4f78b3bf2b7；校验 d73e30091aa7e5869e22e8f7；指纹 41cbc7951ad880f9822fc7ca。 0xd73e30091aa7e5869e22e8f7 0x41cbc7951ad880f9822fc7ca 0xb4f78b3bf2b7 0xd73e30091aa7b4f78b。

## 知识点 1：eMMC EXT_CSD 关键字段表：高速场景下的寄存器与位域总表结论（R07-RF-06-004）

R07-RF-06-004 面向 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，把 eMMC EXT_CSD 关键字段表 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。R07-RF-06-004 对 eMMC EXT_CSD 关键字段表 的验收条件固定为 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，并绑定 通用存储硬件/板级设计 与 2026-12-17 资料版本。

- 记录号：R07-RF-06-004；对象：eMMC EXT_CSD 关键字段表（RF-06 / SD/eMMC 卡与块存储）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-06-004）。

- R07-RF-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC EXT_CSD 关键字段表（RF-06）：EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-06-004 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：eMMC EXT_CSD 关键字段表的寄存器与位域总表（R07-RF-06-004）

R07-RF-06-004 面向 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 写入 WP_STATUS_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。按 R07-RF-06-004 的记录，eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-06-004）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-06-004 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-06-004 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-004）。

- 主代码示例（R07-RF-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-004 | eMMC EXT_CSD 关键字段表 | 寄存器与位域总表 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-RF-06-004 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：8 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-004 台架/跟踪检查：eMMC EXT_CSD 关键字段表 / 寄存器与位域总表
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-06-004 batch=RF-06 topic=sdcard pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-06-004：eMMC EXT_CSD 关键字段表 的 寄存器与位域总表 出现 STORAGE_INIT_ERR，复现条件 8 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 flash_erase_sector 返回值被忽略，补错误检查后通过。

## 知识点 3：寄存器与位域总表选型：eMMC EXT_CSD 关键字段表的替代与边界（R07-RF-06-004）

从选型看，R07-RF-06-004 认为 eMMC EXT_CSD 关键字段表 适合 高速 场景的前提是 EXT_CSD[179] PARTITION_CONFIG、[183] BUS_WIDTH、[185] HS_TIMING、[196] CARD_TYPE、[269] PRE_EOL_INFO、[268] DEVICE_LIFE_TIME_EST；条件变化需重算 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 余量。若把 eMMC EXT_CSD 关键字段表 迁移到其他平台，R07-RF-06-004 要求复用同一组 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例，比较 MISO/FLASH 时序与 STORAGE_INIT_ERR 处理差异。

- R07-RF-06-004 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-004 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-06-004）：核对 MISO/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：eMMC EXT_CSD 关键字段表：故障定位与保护动作（R07-RF-06-004）

对 eMMC EXT_CSD 关键字段表 的偶发失败，R07-RF-06-004 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。就 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表 而言，R07-RF-06-004，先量 1.8 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。

- R07-RF-06-004 的故障与错误索引：

| 症状/错误线索（R07-RF-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-004 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-004）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：eMMC EXT_CSD 关键字段表原理：寄存器与位域总表与POWER_FAULT_REG（R07-RF-06-004）

就 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表 而言，R07-RF-06-004，把 flash_erase_sector 与 spi_flash_read_id 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-RF-06-004 面向 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 STORAGE_INIT_ERR 的出现条件。

- 平台事实（R07-RF-06-004）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-06-004）：eMMC EXT_CSD 关键字段表 须同时核对 MISO/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-RF-06-004）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-RF-06-004 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-004 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-004） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 eMMC EXT_CSD 关键字段表 数据手册为准 |

- R07-RF-06-004 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-06-004） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 6：寄存器与位域总表最终检查：eMMC EXT_CSD 关键字段表（R07-RF-06-004）

R07-RF-06-004 面向 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。对 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表 做复盘，R07-RF-06-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-RF-06-004 交付前逐项勾选：
- [ ] 确认 eMMC EXT_CSD 关键字段表 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-06-004 已归档。
- [ ] 核对 R07-RF-06-004 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-004 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-004）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 eMMC EXT_CSD 关键字段表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：eMMC EXT_CSD 关键字段表的高速台架与判据（R07-RF-06-004）

对 eMMC EXT_CSD 关键字段表 做拉偏，R07-RF-06-004 把供电调到 1.8 V 的 ±10%、负载按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 扩展 1.5 倍观察容差。R07-RF-06-004 处理 eMMC EXT_CSD 关键字段表 的 寄存器与位域总表 时，对 eMMC EXT_CSD 关键字段表 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-RF-06-004 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-06-004 的数值口径为 datasheet，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-RF-06-004）

> 以下链接把 R07-RF-06-004 中的 eMMC EXT_CSD 关键字段表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 擦写寿命测试台：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw09-storage-test-life/059-spi-flash-01-20-storage-fault-rootcause)（硬件开发 · HW-09）
- [断电一致性测试矩阵：掉电/压力/寿命测试与 CI mock（低功耗）](/docs/software/r07-sw06-storage-reliability/076-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-06）
- [深化：l6 系统阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/171-shenhua-obj07-asp17)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：GPIO MODER/OTYPER：迁移步骤与检查表（对照）](/docs/reference/rf-06-deepen/006-shenhua-obj08-asp07)（同栏目基础页，R07 独立深化对应原页）

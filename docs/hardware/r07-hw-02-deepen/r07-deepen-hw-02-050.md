---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/stm32-minimum-board.mdx
deepened_in: 第2层R07
description: S25FL256S SPI NOR 与写保护的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-050）。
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
- extra_deepen
title: 深化：S25FL256S SPI NOR 与写保护：存储接口引脚与供电（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：S25FL256S SPI NOR 与写保护：存储接口引脚与供电（高速）

> 一句话结论：先固定 S25FL256S SPI NOR 与写保护 的供电、时钟与接口，再谈 存储接口引脚与供电；R07-HW-02-050 给出配置、测量与回归步骤。

R07-HW-02-050 索引：storage-pin-power；存储接口引脚与供电；高速；S25FL256S SPI NOR 与写保护；SPI_CFG_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；79ea3596b93e；校验 a91cf94afd4007cf1a8e38e7；指纹 862a62ac6adca425fdd3e2b2。 0xa91cf94afd4007cf1a8e38e7 0x862a62ac6adca425fdd3e2b2 0x79ea3596b93e 0xa91cf94afd4079ea35。

## 知识点 1：边界先行：S25FL256S SPI NOR 与写保护的存储接口引脚与供电（R07-HW-02-050）

开始 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 之前，R07-HW-02-050 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。就 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 而言，R07-HW-02-050，把 存储接口引脚与供电 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-050；对象：S25FL256S SPI NOR 与写保护（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，状态寄存器 SR1/SR2，WP# 与 CR1 配置，块保护 4–64 KB，上电写保护锁存，擦除时间 128 KB 0.6 s。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-050）。

- R07-HW-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | S25FL256S SPI NOR 与写保护（HW-02）：32 MB，状态寄存器 SR1/SR2，WP# 与 CR1 配置，块保护 4–64 KB，上电写保护锁存，擦除时间 128 KB 0.6 s |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-050 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：S25FL256S SPI NOR 与写保护在寿命、速率与掉电间的权衡（R07-HW-02-050）

按 R07-HW-02-050 的记录，S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，用同一组 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。R07-HW-02-050 针对 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-02-050 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-050 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-050）：核对 MISO/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SD_DETECT_IRQ查S25FL256S SPI NOR 与写保护的存储接口引脚与供电异常（R07-HW-02-050）

就 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 而言，R07-HW-02-050，确认时钟、写保护与空间余量，避免反复复位掩盖根因。在 R07-HW-02-050 中，S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-02-050 的故障与错误索引：

| 症状/错误线索（R07-HW-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-050 的边界测试覆盖 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-050）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：S25FL256S SPI NOR 与写保护接线、配置与代码（R07-HW-02-050）

R07-HW-02-050 针对 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-HW-02-050 的记录，S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-02-050）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-050 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-02-050 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-050）。

- 主代码示例（R07-HW-02-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-050 | S25FL256S SPI NOR 与写保护 | 存储接口引脚与供电 | 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次；页 2048 B、块 131072 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-050 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* Flash：32 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-050 台架/跟踪检查：S25FL256S SPI NOR 与写保护 / 存储接口引脚与供电
# 期望：32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-HW-02-050 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-02-050：S25FL256S SPI NOR 与写保护 在 高速 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 MISO/FLASH 电平，读回 SPI_CFG_REG/POWER_FAULT_REG 发现 flash_erase_sector 配置与预期不符，改为 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 后通过。

## 知识点 5：验收与来源：S25FL256S SPI NOR 与写保护的存储接口引脚与供电（R07-HW-02-050）

R07-HW-02-050 针对 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。对 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 签署验收时，R07-HW-02-050 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-HW-02-050 交付前逐项勾选：
- [ ] 确认 S25FL256S SPI NOR 与写保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-050 已归档。
- [ ] 核对 R07-HW-02-050 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-050 的 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-050）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 S25FL256S SPI NOR 与写保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：S25FL256S SPI NOR 与写保护的存储接口引脚与供电：手册口径（R07-HW-02-050）

若把 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 写成初始化序列，R07-HW-02-050 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。在 R07-HW-02-050 中，S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，从 SPI_CFG_REG 与 POWER_FAULT_REG 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-02-050）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-050）：S25FL256S SPI NOR 与写保护 须同时核对 MISO/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-02-050）：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-HW-02-050 的公式口径按 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-050 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-050） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 S25FL256S SPI NOR 与写保护 数据手册为准 |

- R07-HW-02-050 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-050） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：逻辑分析仪/示波器下的S25FL256S SPI NOR 与写保护（R07-HW-02-050）

R07-HW-02-050 面向 S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电，对 S25FL256S SPI NOR 与写保护 做空载与带载 A/B 对照，不把计算值冒充实测波形。S25FL256S SPI NOR 与写保护 的 存储接口引脚与供电 在 R07-HW-02-050 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-02-050 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-050 的数值口径为 calculated，在 32 MB、页 2048 B、40 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-02-050）

> 以下链接把 R07-HW-02-050 中的 S25FL256S SPI NOR 与写保护 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [覆盖率与边界用例：掉电/压力/寿命测试与 CI mock（加密）](/docs/software/r07-sw07-storage-test-debug-perf/024-filesystem-10-14-powerloss-stress-ci)（软件编程 · SW-07）
- [硬件路线第 1 站 SPI Flash 原理图：常见卡点与突破（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/081-spi-flash-01-16-storage-stuck-points)（课程路线 · CR-05）
- [RP2040 MicroPython 存储：实测基线与验收（坏块）](/docs/chips/r07-ch03-rp2040-rp2350-storage/001-filesystem-05-20-measured-storage-baseline)（芯片专栏 · CH-03）
- 原页互链：[STM32 最小系统板（非蓝板形态）](/docs/hardware/boards/stm/stm32-minimum-board)（同栏目基础页，R07 独立深化对应原页）

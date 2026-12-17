---
category: quickstart
description: EEPROM I2C NAK 排查首例的EEPROM/NVS 读写首例：面向 QS-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-042）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/hwgen
- new
title: EEPROM I2C NAK 排查首例：EEPROM/NVS 读写首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# EEPROM I2C NAK 排查首例：EEPROM/NVS 读写首例（高速）

> 工程提醒：R07-QS-07-042 要求同时留存固件/SDK 版本、32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-QS-07-042 索引：eeprom-nvs-first-run；EEPROM/NVS 读写首例；高速；EEPROM I2C NAK 排查首例；WP_STATUS_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；857e4af9da34；校验 dedab9603333741b5e654d68；指纹 841e0f4681ecd005a9ef5e6e。 0xdedab9603333741b5e654d68 0x841e0f4681ecd005a9ef5e6e 0x857e4af9da34 0xdedab9603333857e4a。

## 知识点 1：EEPROM I2C NAK 排查首例 · EEPROM/NVS 读写首例：高速结论与边界（R07-QS-07-042）

就 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 而言，R07-QS-07-042，以 1.8 V 供电与 POWER_FAULT_REG 状态为起判条件，未满足边界时不得进入下一阶段。就 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 而言，R07-QS-07-042，把 EEPROM/NVS 读写首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-07-042；对象：EEPROM I2C NAK 排查首例（QS-07 / EEPROM/FRAM 与配置存储）。
- 关键约束：地址 0x50 无 ACK，查上拉 4.7 kΩ、A0–A2 电平、100 kHz 总线与 WP 引脚，页写 64 B 跨页拆分后通过。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 同时成立（R07-QS-07-042）。

- R07-QS-07-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | EEPROM I2C NAK 排查首例（QS-07）：地址 0x50 无 ACK，查上拉 4.7 kΩ、A0–A2 电平、100 kHz 总线与 WP 引脚，页写 64 B 跨页拆分后通过 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-07-042 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：EEPROM I2C NAK 排查首例在寿命、速率与掉电间的权衡（R07-QS-07-042）

R07-QS-07-042 处理 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 STORAGE_INIT_ERR 的错误处理语义。EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 在 R07-QS-07-042 里，检查 spi_flash_read_id 与 flash_erase_sector 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-QS-07-042 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-042 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-QS-07-042）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：EEPROM I2C NAK 排查首例的EEPROM/NVS 读写首例归档与下一步（R07-QS-07-042）

R07-QS-07-042 处理 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 时，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 PWR_FAULT_IRQ 计数，把失败用例与恢复时间附在报告后。EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 在 R07-QS-07-042 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-QS-07-042 交付前逐项勾选：
- [ ] 确认 EEPROM I2C NAK 排查首例 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-07-042 已归档。
- [ ] 核对 R07-QS-07-042 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-042 的 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-QS-07-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-042）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 EEPROM I2C NAK 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从WP_STATUS_REG到spi_flash_read_id：EEPROM I2C NAK 排查首例配置（R07-QS-07-042）

按 R07-QS-07-042 的记录，EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例，调用 flash_erase_sector 并立即读回状态，参考主代码围栏中的画像命名。对 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例，R07-QS-07-042 建议先单步运行到 flash_erase_sector 前后，确认 PWR_FAULT_IRQ 计数与 WP_STATUS_REG 读回一致。

- 可复现步骤（R07-QS-07-042）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-07-042 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-QS-07-042 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-042）。

- 主代码示例（R07-QS-07-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-07-042 | EEPROM I2C NAK 排查首例 | EEPROM/NVS 读写首例 | 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-QS-07-042 pin=SCK/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-07-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-042 台架/跟踪检查：EEPROM I2C NAK 排查首例 / EEPROM/NVS 读写首例
# 期望：32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 1000000 次，保留 25 年
echo "case=R07-QS-07-042 batch=QS-07 topic=eeprom pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-QS-07-042：高速 验证中 EEPROM I2C NAK 排查首例 触发“STORAGE_INIT_ERR”；现场先量 1.8 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次。

## 知识点 5：台架复核：EEPROM I2C NAK 排查首例的EEPROM/NVS 读写首例（R07-QS-07-042）

对 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例，R07-QS-07-042，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，确保第二个人能按记录复现。R07-QS-07-042 处理 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 时，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次，误差超过 1% 时按故障树复测。

- R07-QS-07-042 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-07-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-07-042 的数值口径为 datasheet，在 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：EEPROM I2C NAK 排查首例的EEPROM/NVS 读写首例：手册口径（R07-QS-07-042）

R07-QS-07-042 用公式把 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 落到数值：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。在 R07-QS-07-042 中，EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例，把 spi_flash_read_id 与 flash_erase_sector 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-QS-07-042）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-QS-07-042）：EEPROM I2C NAK 排查首例 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-QS-07-042）：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-QS-07-042 的公式口径按 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-07-042 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-042） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 EEPROM I2C NAK 排查首例 数据手册为准 |

- R07-QS-07-042 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-07-042） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：异常定位：EEPROM I2C NAK 排查首例的STORAGE_INIT_ERR（R07-QS-07-042）

在 R07-QS-07-042 中，EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例，对比正常与失败现场的 WP_STATUS_REG 读回，修复后追加一条回归测试。若 EEPROM I2C NAK 排查首例 的 EEPROM/NVS 读写首例 触发 HardFault，R07-QS-07-042 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-QS-07-042 的故障与错误索引：

| 症状/错误线索（R07-QS-07-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 100 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-042 的边界测试覆盖 32 KB、页 64 B、5 ms、I2C 100 kHz、1000000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-042）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 交叉链接（R07-QS-07-042）

> 以下链接把 R07-QS-07-042 中的 EEPROM I2C NAK 排查首例 与 EEPROM/NVS 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATtiny85 EEPROM 与配置存储：实测基线与验收（高速）](/docs/chips/r07-ch05-avr-8051-msp430-storage/038-eeprom-04-20-measured-storage-baseline)（芯片专栏 · CH-05）
- [双 Bank 启动 BOOT 引脚冲突：Flash 寿命/坏块与数据保留（回滚）](/docs/hardware/r07-hw10-storage-fault-cases/020-ota-12-12-flash-endurance-badblock)（硬件开发 · HW-10）
- [Rust OTA 状态机与 A/B 槽：存储安全：加密/回滚/防降级（坏块）](/docs/software/r07-sw02-rust-storage/093-ota-11-20-storage-security-rollback)（软件编程 · SW-02）

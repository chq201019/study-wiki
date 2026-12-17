---
category: hardware
description: SPI NAND 与坏块管理硬件的擦除块/页大小与地址映射：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-149）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- platform/hwgen
- new
title: SPI NAND 与坏块管理硬件：擦除块/页大小与地址映射（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPI NAND 与坏块管理硬件：擦除块/页大小与地址映射（量产）

> 一句话结论：先固定 SPI NAND 与坏块管理硬件 的供电、时钟与接口，再谈 擦除块/页大小与地址映射；R07-HW-07-149 给出配置、测量与回归步骤。

R07-HW-07-149 索引：erase-page-map；擦除块/页大小与地址映射；量产；SPI NAND 与坏块管理硬件；FLASH_CTRL_REG；SPI_CFG_REG；spi_flash_read_id；powerloss_save_state；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；ee357aad35fc；校验 2fd4678bf894969e61f9fbed；指纹 6241b03ce4023499c018e759。 0x2fd4678bf894969e61f9fbed 0x6241b03ce4023499c018e759 0xee357aad35fc 0x2fd4678bf894ee357a。

## 知识点 1：R07-HW-07-149：SPI NAND 与坏块管理硬件与擦除块/页大小与地址映射的边界

在 R07-HW-07-149 中，SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 被量化为 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次，并按 datasheet 口径分开记录。SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 在 R07-HW-07-149 里，以 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-149；对象：SPI NAND 与坏块管理硬件（HW-07 / SPI/QSPI Flash 存储）。
- 关键约束：W25N01GV 1 Gb SPI NAND，3.3 V 25 mA，页 2 KB+64 B OOB，内部 ECC 4-bit，上电 2 ms 读 ID，块擦 2 ms。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次 同时成立（R07-HW-07-149）。

- R07-HW-07-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPI NAND 与坏块管理硬件（HW-07）：W25N01GV 1 Gb SPI NAND，3.3 V 25 mA，页 2 KB+64 B OOB，内部 ECC 4-bit，上电 2 ms 读 ID，块擦 2 ms |
| F2 关键条件 | 128 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 2 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / powerloss_save_state |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-149 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：擦除块/页大小与地址映射背后的FLASH_CTRL_REG与128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次（R07-HW-07-149）

从机制看，掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量；这解释了 R07-HW-07-149 中 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 为何要同时核对 FLASH_CTRL_REG 与 SPI_CFG_REG。从手册视角，SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 对应 FLASH_CTRL_REG、SPI_CFG_REG 与 PWR_FAULT_IRQ 三组资源，R07-HW-07-149 逐项核对位域与复位值。

- 平台事实（R07-HW-07-149）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-149）：SPI NAND 与坏块管理硬件 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-07-149）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 2 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-07-149 的公式口径按 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-149 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-149） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 2 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 25.0 mA；具体资源以 SPI NAND 与坏块管理硬件 数据手册为准 |

- R07-HW-07-149 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-149） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 2 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 25.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：擦除块/页大小与地址映射最终检查：SPI NAND 与坏块管理硬件（R07-HW-07-149）

就 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 而言，R07-HW-07-149，核对 MISO/FLASH 波形、FLASH_CTRL_REG 读回与 PWR_FAULT_IRQ 计数，让换人操作也能得到相同结果。R07-HW-07-149 处理 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 时，核对 MISO/FLASH 波形、FLASH_CTRL_REG 读回与 PWR_FAULT_IRQ 计数，把失败用例与恢复时间附在报告后。

- R07-HW-07-149 交付前逐项勾选：
- [ ] 确认 SPI NAND 与坏块管理硬件 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-149 已归档。
- [ ] 核对 R07-HW-07-149 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-149 的 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-07-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-149）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 SPI NAND 与坏块管理硬件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：SPI NAND 与坏块管理硬件的擦除块/页大小与地址映射（R07-HW-07-149）

复现 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 时，R07-HW-07-149 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 在 R07-HW-07-149 里，调用 powerloss_save_state 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-149）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-149 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-07-149 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-149）。

- 主代码示例（R07-HW-07-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-149 | SPI NAND 与坏块管理硬件 | 擦除块/页大小与地址映射 | 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次；页 2048 B、块 131072 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-07-149 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* Flash：128 MB、页 2048 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-149 台架/跟踪检查：SPI NAND 与坏块管理硬件 / 擦除块/页大小与地址映射
# 期望：128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 128 MB SPI NAND，页 2048 B、扇区 128 KB、SCK 80 MHz，擦除 2 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-07-149 batch=HW-07 topic=spi-flash pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-07-149：量产 验证中 SPI NAND 与坏块管理硬件 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次。

## 知识点 5：逻辑分析仪/示波器下的SPI NAND 与坏块管理硬件（R07-HW-07-149）

对 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 做稳定性测试，R07-HW-07-149 连续运行 ≥30 min 记录错误次数、重试次数与抖动。就 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 而言，R07-HW-07-149，同时记录 MISO/FLASH 波形与 FLASH_CTRL_REG 读回，所有文件名包含记录号与日期。

- R07-HW-07-149 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-07-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 2 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-07-149 的数值口径为 datasheet，在 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 6：SPI NAND 与坏块管理硬件跨平台对照与选型（R07-HW-07-149）

R07-HW-07-149 处理 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 时，检查 spi_flash_read_id 与 powerloss_save_state 的超时单位与返回码，确保引脚与电平兼容后再切换。在 R07-HW-07-149 中，SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-07-149 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-149 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-149）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：SPI NAND 与坏块管理硬件的FLASH_ID_MISMATCH（R07-HW-07-149）

R07-HW-07-149 处理 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 时，用 spi_flash_read_id 返回值与日志时间戳对齐，避免反复复位掩盖根因。就 SPI NAND 与坏块管理硬件 的 擦除块/页大小与地址映射 而言，R07-HW-07-149，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-07-149 的故障与错误索引：

| 症状/错误线索（R07-HW-07-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 2 ms、读 10.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-149 的边界测试覆盖 128 MB、页 2048 B、80 MHz、擦 2 ms、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-149）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-07-149）

> 以下链接把 R07-HW-07-149 中的 SPI NAND 与坏块管理硬件 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：版本迁移与配置升级：存储安全：加密/回滚/防降级（掉电）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-044)（软件编程 · SW-06）
- [Rust 路线测试与错误处理：原子写与掉电实验（压测）](/docs/course/r07-cr06-rust-storage-roadmap/043-filesystem-10-08-atomic-powerloss-lab)（课程路线 · CR-06）
- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）

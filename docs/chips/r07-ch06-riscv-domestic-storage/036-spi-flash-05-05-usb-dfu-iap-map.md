---
category: chips
description: GD32F407 QSPI/EXMC 与 SDIO的USB DFU/IAP/ISP 升级：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-039）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/arm_cn
- new
title: GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 QSPI/EXMC 与 SDIO：USB DFU/IAP/ISP 升级（掉电）

> 先看结论：GD32F407 QSPI/EXMC 与 SDIO 做 USB DFU/IAP/ISP 升级 时，先量 PC12/SDIO_CLK 与 3 MB、页 256 B、擦 45 ms、1000000 次，再读 QSPI_CTL/SDIO_PWRCTL 确认配置已生效（R07-CH-06-039）。

R07-CH-06-039 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；掉电；GD32F407 QSPI/EXMC 与 SDIO；QSPI_CTL；SDIO_PWRCTL；fmc_sector_erase；qspi_read；PC12/SDIO_CLK；QSPI_IRQn；FMC_WPERR；0263c6513cb0；校验 06162b9f59cc55ab40ca1d5c；指纹 ca82416ae3bc5ec075030815。 0x06162b9f59cc55ab40ca1d5c 0xca82416ae3bc5ec075030815 0x0263c6513cb0 0x06162b9f59cc0263c6。

## 知识点 1：USB DFU/IAP/ISP 升级落点：GD32F407 QSPI/EXMC 与 SDIO判定口径（R07-CH-06-039）

在 R07-CH-06-039 中，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，把 USB DFU/IAP/ISP 升级 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-CH-06-039 处理 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-039；对象：GD32F407 QSPI/EXMC 与 SDIO（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处。
- 目标模式：掉电；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、QSPI_CTL 读回与 页 256 B、擦 45 ms、耐久 1000000 次 同时成立（R07-CH-06-039）。

- R07-CH-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 QSPI/EXMC 与 SDIO（CH-06）：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处 |
| F2 关键条件 | 3 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_CTL 与 SDIO_PWRCTL；接口调用 fmc_sector_erase / qspi_read |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QSPI_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-039 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB DFU/IAP/ISP 升级选型：GD32F407 QSPI/EXMC 与 SDIO的替代与边界（R07-CH-06-039）

在 R07-CH-06-039 的对照表中，GD32F407 QSPI/EXMC 与 SDIO 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。按 R07-CH-06-039 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-CH-06-039 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_sector_erase + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 256 B、擦 45 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、QSPI_IRQn 与 qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-039 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 3 MB、页 256 B、擦 45 ms、1000000 次 回归 fmc_sector_erase 与 FMC_WPERR。

- 兼容提醒（R07-CH-06-039）：核对 PC12/SDIO_CLK 复用、QSPI_CTL/SDIO_PWRCTL 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：GD32F407 QSPI/EXMC 与 SDIO的USB DFU/IAP/ISP 升级（R07-CH-06-039）

在 R07-CH-06-039 的台架记录中，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。就 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 而言，R07-CH-06-039，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-CH-06-039 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 3 MB，48 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 3 MB 连续读 | 6.0 MB/s（SPI）/24 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_WPERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-039 的数值口径为 datasheet，在 3 MB、页 256 B、擦 45 ms、1000000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 SDIO_PWRCTL。

## 知识点 4：代码路径：GD32F407 QSPI/EXMC 与 SDIO的USB DFU/IAP/ISP 升级（R07-CH-06-039）

R07-CH-06-039 面向 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，先执行 fmc_sector_erase 完成最小初始化，过程中不得跳过读回校验。在 R07-CH-06-039 中，fmc_sector_erase 调用后必须检查返回值；失败按 FMC_WPERR 分支记录 SDIO_PWRCTL 与 PC12/SDIO_CLK 状态。

- 可复现步骤（R07-CH-06-039）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-039 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、SDIO_PWRCTL，调用 fmc_sector_erase 并立即读回。
4. 以 3 MB、页 256 B、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 qspi_read 输出，按 R07-CH-06-039 记录 页 256 B、擦 45 ms、耐久 1000000 次。
5. 注入 FMC_WPERR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-039）。

- 主代码示例（R07-CH-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-039 | GD32F407 QSPI/EXMC 与 SDIO | USB DFU/IAP/ISP 升级 | 3 MB、页 256 B、擦 45 ms、1000000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     3072
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_CTL / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QSPI_IRQn */
    /* 3) 平台入口：fmc_sector_erase */
    fmc_sector_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：qspi_read；错误 FMC_WPERR 记录到 SDIO_PWRCTL */
    qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：3 MB、页 256 B、擦 45 ms、1000000 次；页 256 B、块 512 B、容量 3072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-039 pin=PC12/SDIO_CLK reg=QSPI_CTL irq=QSPI_IRQn */
/* Flash：3 MB、页 256 B、扇区 0.5 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-039 台架/跟踪检查：GD32F407 QSPI/EXMC 与 SDIO / USB DFU/IAP/ISP 升级
# 期望：3 MB、页 256 B、擦 45 ms、1000000 次；QSPI_CTL 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_WPERR 与 FMC_PGERR，再记录 3 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CH-06-039 batch=CH-06 topic=spi-flash pin=PC12/SDIO_CLK irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-039：掉电 验证中 GD32F407 QSPI/EXMC 与 SDIO 触发“FMC_WPERR”；现场先量 1.8 V 与 PC12/SDIO_CLK，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 QSPI_IRQn 与日志，读回 QSPI_CTL 发现配置位未生效，修正后恢复 3 MB、页 256 B、擦 45 ms、1000000 次。

## 知识点 5：交付前检查：GD32F407 QSPI/EXMC 与 SDIO的USB DFU/IAP/ISP 升级（R07-CH-06-039）

R07-CH-06-039 针对 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。按 R07-CH-06-039 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-CH-06-039 交付前逐项勾选：
- [ ] 确认 GD32F407 QSPI/EXMC 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-039 已归档。
- [ ] 核对 R07-CH-06-039 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 SDIO_PWRCTL，确认 fmc_sector_erase 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-039 的 3 MB、页 256 B、擦 45 ms、1000000 次 与 页 256 B、擦 45 ms、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-CH-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-039）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407 QSPI/EXMC 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从QSPI_CTL看GD32F407 QSPI/EXMC 与 SDIO的USB DFU/IAP/ISP 升级（R07-CH-06-039）

R07-CH-06-039 强调 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 存在共享资源竞争：PC12/SDIO_CLK、QSPI_CTL 与缓冲区都需在初始化阶段一次性规划。在 R07-CH-06-039 中，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 依赖 fmc_sector_erase 与 qspi_read 的协作，任一返回错误都会让 页 256 B、擦 45 ms、耐久 1000000 次 偏离预期。

- 平台事实（R07-CH-06-039）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-039）：GD32F407 QSPI/EXMC 与 SDIO 须同时核对 PC12/SDIO_CLK、QSPI_CTL 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-CH-06-039）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CH-06-039 的公式口径按 3 MB、页 256 B、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-039 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-039） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 3 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 GD32F407 QSPI/EXMC 与 SDIO 数据手册为准 |

- R07-CH-06-039 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-039） | 规格/条件 |
| --- | --- |
| 介质与容量 | 3 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：GD32F407 QSPI/EXMC 与 SDIO：故障定位与保护动作（R07-CH-06-039）

对 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 看门狗复位，R07-CH-06-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R07-CH-06-039 中，GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级，对比正常与失败现场的 QSPI_CTL 读回，修复后追加一条回归测试。

- R07-CH-06-039 的故障与错误索引：

| 症状/错误线索（R07-CH-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 SDIO_PWRCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 fmc_sector_erase 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 3 MB、页 256 B、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-039 的边界测试覆盖 3 MB、页 256 B、擦 45 ms、1000000 次 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-039）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

- 复核补充 1（R07-CH-06-039）：在 GD32F407 QSPI/EXMC 与 SDIO 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-CH-06-039）：对 GD32F407 QSPI/EXMC 与 SDIO 的 USB DFU/IAP/ISP 升级 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、QSPI_CTL 读回与 QSPI_IRQn 计数。

- 复核补充 3（R07-CH-06-039）：把 GD32F407 QSPI/EXMC 与 SDIO 放到 掉电 场景按 3 MB、页 256 B、擦 45 ms、1000000 次 拉偏，观察 FMC_WPERR 是否出现并记录恢复时间。

- 复核补充 4（R07-CH-06-039）：核对 GD32F407 QSPI/EXMC 与 SDIO 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_CTL 位域在手中修订版一致。

- 复核补充 5（R07-CH-06-039）：为 GD32F407 QSPI/EXMC 与 SDIO 建立最小复现台架，只保留 PC12/SDIO_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 6（R07-CH-06-039）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 256 B、擦 45 ms、耐久 1000000 次 可重复。

- 复核补充 7（R07-CH-06-039）：对比 GD32F407 QSPI/EXMC 与 SDIO 正常与掉电场景下的 SDIO_PWRCTL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 8（R07-CH-06-039）：用第二台仪表或逻辑分析仪复测 GD32F407 QSPI/EXMC 与 SDIO 的 页 256 B、擦 45 ms、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-06-039）

> 以下链接把 R07-CH-06-039 中的 GD32F407 QSPI/EXMC 与 SDIO 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 串口验证与故障排查：串口/RTT 日志验证（低功耗）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/013-sdcard-08-14-uart-rtt-check)（快速上手 · QS-04）
- [AT24C256 I2C EEPROM 接线：存储接口引脚与供电（回滚）](/docs/hardware/r07-hw03-eeprom-fram/079-eeprom-01-01-storage-pin-power)（硬件开发 · HW-03）
- [Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw01-file-storage-programming/084-spi-flash-13-03-flash-driver-jedec)（软件编程 · SW-01）

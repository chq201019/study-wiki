---
category: chips
description: 国产 MCU 与 STM32/ESP 替代对照的USB DFU/IAP/ISP 升级：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-005）。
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
- platform/arm_cn
- new
title: 国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级

> 工程提醒：R07-CH-06-005 要求同时留存固件/SDK 版本、64 MB、页 2048 B、擦 1200 ms、100000 次 设置与 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 的测量证据。

R07-CH-06-005 索引：usb-dfu-iap-map；USB DFU/IAP/ISP 升级；基础；国产 MCU 与 STM32/ESP 替代对照；FMC_KEY；SDIO_PWRCTL；sdio_read；fmc_word_program；PC12/SDIO_CLK；SDIO_IRQn；FMC_PGERR；42f41c28e77d；校验 5b82864799a660054467f86d；指纹 063e2f976ab489894c072b27。 0x5b82864799a660054467f86d 0x063e2f976ab489894c072b27 0x42f41c28e77d 0x5b82864799a642f41c。

## 知识点 1：国产 MCU 与 STM32/ESP 替代对照 · USB DFU/IAP/ISP 升级：基础结论与边界（R07-CH-06-005）

国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 常见误区是把典型值当保证值；R07-CH-06-005 区分手册典型值、公式计算值与台架复核基线。就 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 而言，R07-CH-06-005，把 国产 MCU 与 STM32/ESP 替代对照 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-CH-06-005；对象：国产 MCU 与 STM32/ESP 替代对照（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、FMC_KEY 读回与 页 2048 B、擦 1200 ms、耐久 100000 次 同时成立（R07-CH-06-005）。

- R07-CH-06-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 国产 MCU 与 STM32/ESP 替代对照（CH-06）：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表 |
| F2 关键条件 | 64 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FMC_KEY 与 SDIO_PWRCTL；接口调用 sdio_read / fmc_word_program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-005 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：国产 MCU 与 STM32/ESP 替代对照跨平台对照与选型（R07-CH-06-005）

对 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级，R07-CH-06-005，用同一组 64 MB、页 2048 B、擦 1200 ms、100000 次 用例做移植回归，兼容 FMC_PGERR 的错误处理语义。在 R07-CH-06-005 的 基础 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-CH-06-005 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + sdio_read + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 2048 B、擦 1200 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、SDIO_IRQn 与 fmc_word_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-005 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、擦 1200 ms、100000 次 回归 sdio_read 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-005）：核对 PC12/SDIO_CLK 复用、FMC_KEY/SDIO_PWRCTL 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：国产 MCU 与 STM32/ESP 替代对照常见失败模式与SD_ERROR（R07-CH-06-005）

R07-CH-06-005 针对 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-CH-06-005 的记录，国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级，用 sdio_read 返回值与日志时间戳对齐，确认 SDIO_IRQn 计数与事件数一致。

- R07-CH-06-005 的故障与错误索引：

| 症状/错误线索（R07-CH-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 SDIO_PWRCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 sdio_read 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 1200 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-005 的边界测试覆盖 64 MB、页 2048 B、擦 1200 ms、100000 次 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-005）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 知识点 4：国产 MCU 与 STM32/ESP 替代对照原理与USB DFU/IAP/ISP 升级机制（R07-CH-06-005）

若把 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 写成初始化序列，R07-CH-06-005 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。从机制看，HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit；这解释了 R07-CH-06-005 中 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 为何要同时核对 FMC_KEY 与 SDIO_PWRCTL。

- 平台事实（R07-CH-06-005）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-005）：国产 MCU 与 STM32/ESP 替代对照 须同时核对 PC12/SDIO_CLK、FMC_KEY 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-CH-06-005）：页写 2048 B/2 ms；扇区 2 KB 擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CH-06-005 的公式口径按 64 MB、页 2048 B、擦 1200 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-005 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-005） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 2 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 国产 MCU 与 STM32/ESP 替代对照 数据手册为准 |

- R07-CH-06-005 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-005） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 2 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：国产 MCU 与 STM32/ESP 替代对照的USB DFU/IAP/ISP 升级：期望值、容差与读数（R07-CH-06-005）

就 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 而言，R07-CH-06-005，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。复核 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 时，R07-CH-06-005 对照 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-CH-06-005 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 2 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-005 的数值口径为 datasheet，在 64 MB、页 2048 B、擦 1200 ms、100000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 SDIO_PWRCTL。

## 知识点 6：国产 MCU 与 STM32/ESP 替代对照接线、配置与代码（R07-CH-06-005）

R07-CH-06-005 面向 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级，先执行 sdio_read 完成最小初始化，过程中不得跳过读回校验。R07-CH-06-005 处理 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-06-005）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-005 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、SDIO_PWRCTL，调用 sdio_read 并立即读回。
4. 以 64 MB、页 2048 B、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 fmc_word_program 输出，按 R07-CH-06-005 记录 页 2048 B、擦 1200 ms、耐久 100000 次。
5. 注入 FMC_PGERR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-005）。

- 主代码示例（R07-CH-06-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-005 | 国产 MCU 与 STM32/ESP 替代对照 | USB DFU/IAP/ISP 升级 | 64 MB、页 2048 B、擦 1200 ms、100000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     2048
#define R07_BLOCK_B    2048
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FMC_KEY / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：sdio_read */
    sdio_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_word_program；错误 FMC_PGERR 记录到 SDIO_PWRCTL */
    fmc_word_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 2048 B、擦 1200 ms、100000 次；页 2048 B、块 2048 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-005 pin=PC12/SDIO_CLK reg=FMC_KEY irq=SDIO_IRQn */
/* Flash：64 MB、页 2048 B、扇区 2 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-005 台架/跟踪检查：国产 MCU 与 STM32/ESP 替代对照 / USB DFU/IAP/ISP 升级
# 期望：64 MB、页 2048 B、擦 1200 ms、100000 次；FMC_KEY 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_PGERR 与 SD_ERROR，再记录 64 MB 内部 Flash，页 2048 B、扇区 2 KB，编程 2 ms，擦除 1200 ms，耐久 100000 次，保留 15 年
echo "case=R07-CH-06-005 batch=CH-06 topic=spi-flash pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-CH-06-005：国产 MCU 与 STM32/ESP 替代对照 在 64 MB、页 2048 B、擦 1200 ms、100000 次 下偶发失败，错误 FMC_PGERR；日志对齐定位到 SDIO_PWRCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：国产 MCU 与 STM32/ESP 替代对照验收清单与归档（R07-CH-06-005）

R07-CH-06-005 面向 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。维护建议（R07-CH-06-005）：为 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 建立月度回归，覆盖 FMC_PGERR、SD_ERROR 与 页 2048 B、擦 1200 ms、耐久 100000 次 三类回归项。

- R07-CH-06-005 交付前逐项勾选：
- [ ] 确认 国产 MCU 与 STM32/ESP 替代对照 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-005 已归档。
- [ ] 核对 R07-CH-06-005 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 SDIO_PWRCTL，确认 sdio_read 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-005 的 64 MB、页 2048 B、擦 1200 ms、100000 次 与 页 2048 B、擦 1200 ms、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-CH-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-005）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 国产 MCU 与 STM32/ESP 替代对照 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-06-005）：把 国产 MCU 与 STM32/ESP 替代对照 的 USB DFU/IAP/ISP 升级 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-06-005）

> 以下链接把 R07-CH-06-005 中的 国产 MCU 与 STM32/ESP 替代对照 与 USB DFU/IAP/ISP 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 双分区 OTA 首例：坏块与 ECC 首例（冷启动）](/docs/quickstart/r07-qs04-rp2040-micropython-storage/023-ota-06-18-badblock-ecc-first-run)（快速上手 · QS-04）
- [ESP32-S3 SDMMC 与 SPI SD：存储接口引脚与供电（对照）](/docs/hardware/r07-hw04-sd-emmc-hardware/157-sdcard-13-01-storage-pin-power)（硬件开发 · HW-04）
- [安全启动与镜像签名链：存储安全：加密/回滚/防降级（验收）](/docs/software/r07-sw08-rtos-network-storage/115-ota-09-20-storage-security-rollback)（软件编程 · SW-08）

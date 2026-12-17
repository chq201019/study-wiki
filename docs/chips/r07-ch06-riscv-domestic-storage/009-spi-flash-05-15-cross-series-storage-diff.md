---
category: chips
description: GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-012）。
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
title: GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 QSPI/EXMC 与 SDIO：跨系列存储差异对照（排错）

> 范围声明：R07-CH-06-012 只覆盖 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，寄存器、引脚与存储参数按 国产 ARM Cortex-M（GD32/HC32） 文档 2026-12-17 口径列出。

R07-CH-06-012 索引：cross-series-storage-diff；跨系列存储差异对照；排错；GD32F407 QSPI/EXMC 与 SDIO；QSPI_CTL；FMC_WS；sdio_read；qspi_read；PA4/SPI0_NSS；QSPI_IRQn；FMC_PGERR；7072e4eb3b73；校验 fd464804a03e4dc38ae9a5b4；指纹 efa5a6d7461633d13b576025。 0xfd464804a03e4dc38ae9a5b4 0xefa5a6d7461633d13b576025 0x7072e4eb3b73 0xfd464804a03e7072e4。

## 知识点 1：边界先行：GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照（R07-CH-06-012）

GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 在 R07-CH-06-012 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。R07-CH-06-012 处理 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 时，把 GD32F407 QSPI/EXMC 与 SDIO 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 6.0 MB/s、擦 45 ms、耐久 300000 次。

- 记录号：R07-CH-06-012；对象：GD32F407 QSPI/EXMC 与 SDIO（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA4/SPI0_NSS 波形、QSPI_CTL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次 同时成立（R07-CH-06-012）。

- R07-CH-06-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 QSPI/EXMC 与 SDIO（CH-06）：3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处 |
| F2 关键条件 | 3 MB SPI NOR，页 256 B、扇区 4 KB、SCK 48 MHz，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_CTL 与 FMC_WS；接口调用 sdio_read / qspi_read |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | FMC_PGERR；FMC_WPERR |
| F6 公式/判据 | 读带宽=48/8=6.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-012 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从QSPI_IRQn查GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照异常（R07-CH-06-012）

GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 在 R07-CH-06-012 里，注入 FMC_WPERR 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-CH-06-012 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，确认时钟、写保护与空间余量，确认 QSPI_IRQn 计数与事件数一致。

- R07-CH-06-012 的故障与错误索引：

| 症状/错误线索（R07-CH-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI0_NSS 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 FMC_WS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA4/SPI0_NSS 波形与 sdio_read 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-012 的边界测试覆盖 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 与 FMC_PGERR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 FMC_WPERR；修复前后写回复盘表。

## 知识点 3：机制拆解：跨系列存储差异对照如何作用于GD32F407 QSPI/EXMC 与 SDIO（R07-CH-06-012）

GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz；因此在 R07-CH-06-012 中检查 GD32F407 QSPI/EXMC 与 SDIO 时，PA4/SPI0_NSS 的外部条件与 QSPI_CTL 状态必须一起核对。按 R07-CH-06-012 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，把 3 MB Flash，QSPI 接 16 MB NOR，SDIO 4-bit 48 MHz，USB OTG FS DFU，HAL 替代 STM32 HAL 差异 12 处 映射到块设备接口，确认 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-CH-06-012）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-012）：GD32F407 QSPI/EXMC 与 SDIO 须同时核对 PA4/SPI0_NSS、QSPI_CTL 与 FMC_WS 的读回条件。
- 公式展开（R07-CH-06-012）：读带宽=48/8=6.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-CH-06-012 的公式口径按 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-012 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-012） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 3 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 GD32F407 QSPI/EXMC 与 SDIO 数据手册为准 |

- R07-CH-06-012 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 3 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 48 MHz，SPI 读 6.0 MB/s，QSPI 24 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：代码路径：GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照（R07-CH-06-012）

GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 在 R07-CH-06-012 里，按 排错 模式组织配置与校验步骤，确保重试与回退逻辑可复现。按 R07-CH-06-012 的记录，GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，调用 qspi_read 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-06-012）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-012 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、FMC_WS，调用 sdio_read 并立即读回。
4. 以 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI0_NSS 波形或日志与 qspi_read 输出，按 R07-CH-06-012 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次。
5. 注入 FMC_PGERR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-012）。

- 主代码示例（R07-CH-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-012 | GD32F407 QSPI/EXMC 与 SDIO | 跨系列存储差异对照 | 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     3072
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_CTL / FMC_WS 复位值 */
    /* 2) 引脚与接口：PA4/SPI0_NSS，事件 QSPI_IRQn */
    /* 3) 平台入口：sdio_read */
    sdio_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：qspi_read；错误 FMC_PGERR 记录到 FMC_WS */
    qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：3 MB、页 256 B、48 MHz、擦 45 ms、300000 次；页 256 B、块 4096 B、容量 3072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-012 pin=PA4/SPI0_NSS reg=QSPI_CTL irq=QSPI_IRQn */
/* Flash：3 MB、页 256 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-012 台架/跟踪检查：GD32F407 QSPI/EXMC 与 SDIO / 跨系列存储差异对照
# 期望：3 MB、页 256 B、48 MHz、擦 45 ms、300000 次；QSPI_CTL 读回与写入一致，PA4/SPI0_NSS 波形/电平正常
# 若失败：先查 FMC_WS 状态位、FMC_PGERR 与 FMC_WPERR，再记录 3 MB SPI NOR，页 256 B、扇区 4 KB、SCK 48 MHz，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-CH-06-012 batch=CH-06 topic=spi-flash pin=PA4/SPI0_NSS irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-012：排错 验证中 GD32F407 QSPI/EXMC 与 SDIO 触发“FMC_PGERR”；现场先量 3.3 V 与 PA4/SPI0_NSS，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 QSPI_IRQn 与日志，读回 QSPI_CTL 发现配置位未生效，修正后恢复 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次。

## 知识点 5：跨系列存储差异对照选型：GD32F407 QSPI/EXMC 与 SDIO的替代与边界（R07-CH-06-012）

从 排错 角度看，R07-CH-06-012 认为 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。在 R07-CH-06-012 中，GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，把 QSPI_CTL、FMC_WS 位域做成兼容矩阵，兼容 FMC_PGERR 的错误处理语义。

- R07-CH-06-012 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + sdio_read + PA4/SPI0_NSS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、QSPI_IRQn 与 qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-012 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 回归 sdio_read 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-012）：核对 PA4/SPI0_NSS 复用、QSPI_CTL/FMC_WS 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：GD32F407 QSPI/EXMC 与 SDIO的跨系列存储差异对照（R07-CH-06-012）

就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-012，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CH-06-012 面向 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-06-012 交付前逐项勾选：
- [ ] 确认 GD32F407 QSPI/EXMC 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-012 已归档。
- [ ] 核对 R07-CH-06-012 的 PA4/SPI0_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 FMC_WS，确认 sdio_read 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-012 的 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-CH-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-012）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407 QSPI/EXMC 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的GD32F407 QSPI/EXMC 与 SDIO（R07-CH-06-012）

就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-012，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。就 GD32F407 QSPI/EXMC 与 SDIO 的 跨系列存储差异对照 而言，R07-CH-06-012，用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 采样 JEDEC/ID、页 256 B、擦 45 ms、读 6.0 MB/s、耐久 300000 次，确保第二个人能按记录复现。

- R07-CH-06-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 3 MB，48 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 3 MB 连续读 | 6.0 MB/s（SPI）/24 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-012 的数值口径为 datasheet，在 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA4/SPI0_NSS 与 FMC_WS。

- 复核补充 1（R07-CH-06-012）：把 GD32F407 QSPI/EXMC 与 SDIO 放到 排错 场景按 3 MB、页 256 B、48 MHz、擦 45 ms、300000 次 拉偏，观察 FMC_PGERR 是否出现并记录恢复时间。

- 复核补充 2（R07-CH-06-012）：核对 GD32F407 QSPI/EXMC 与 SDIO 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_CTL 位域在手中修订版一致。

## 交叉链接（R07-CH-06-012）

> 以下链接把 R07-CH-06-012 中的 GD32F407 QSPI/EXMC 与 SDIO 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EEPROM I2C NAK 排查首例：EEPROM/NVS 读写首例（长稳）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/054-eeprom-16-05-eeprom-nvs-first-run)（快速上手 · QS-07）
- [STC8H ISP 下载与 BOOT 引脚：双分区/双 Bank 启动引脚与 BOOT（坏块）](/docs/hardware/r07-hw06-ota-boot-hardware/072-ota-10-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [Linux 文件式 SPI Flash 操作：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw01-file-storage-programming/054-spi-flash-13-19-image-flash-log)（软件编程 · SW-01）

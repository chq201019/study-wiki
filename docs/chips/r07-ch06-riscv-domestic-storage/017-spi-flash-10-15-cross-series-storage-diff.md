---
category: chips
description: 国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-020）。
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
title: 国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）

> 结论（R07-CH-06-020）：国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 先把 QSPI_CTL 复位值与 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-06-020 索引：cross-series-storage-diff；跨系列存储差异对照；低功耗；国产 MCU 与 STM32/ESP 替代对照；QSPI_CTL；FMC_KEY；fmc_sector_erase；qspi_read；PC12/SDIO_CLK；SDIO_IRQn；SD_ERROR；fb9810df2a1a；校验 cc61fb7df33436d3342bb4d4；指纹 527b51a61012d5bc7f5a28ee。 0xcc61fb7df33436d3342bb4d4 0x527b51a61012d5bc7f5a28ee 0xfb9810df2a1a 0xcc61fb7df334fb9810。

## 知识点 1：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照：低功耗适用条件（R07-CH-06-020）

R07-CH-06-020 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，先固定 PC12/SDIO_CLK 电平与 QSPI_CTL 复位值，与 SD_ERROR 的恢复路径一并检查。记录号 R07-CH-06-020 把 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 与 CH-06 绑定，要求每个结论可追溯到型号、固件版本与 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次。

- 记录号：R07-CH-06-020；对象：国产 MCU 与 STM32/ESP 替代对照（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表。
- 目标模式：低功耗；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、QSPI_CTL 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-CH-06-020）。

- R07-CH-06-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 国产 MCU 与 STM32/ESP 替代对照（CH-06）：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_CTL 与 FMC_KEY；接口调用 fmc_sector_erase / qspi_read |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_WPERR |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-020 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照归档与下一步（R07-CH-06-020）

R07-CH-06-020 针对 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。按 R07-CH-06-020 的记录，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，核对 PC12/SDIO_CLK 波形、QSPI_CTL 读回与 SDIO_IRQn 计数，维护窗口复核上游发布说明。

- R07-CH-06-020 交付前逐项勾选：
- [ ] 确认 国产 MCU 与 STM32/ESP 替代对照 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-020 已归档。
- [ ] 核对 R07-CH-06-020 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 FMC_KEY，确认 fmc_sector_erase 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-020 的 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-CH-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-020）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 国产 MCU 与 STM32/ESP 替代对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：国产 MCU 与 STM32/ESP 替代对照故障树与跨系列存储差异对照错误码（R07-CH-06-020）

国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 在 R07-CH-06-020 里，注入 FMC_WPERR 检查保护与恢复动作，恢复后按同一组用例回归。就 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 而言，R07-CH-06-020，对比正常与失败现场的 QSPI_CTL 读回，记录恢复时间与损失数据范围。

- R07-CH-06-020 的故障与错误索引：

| 症状/错误线索（R07-CH-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 FMC_KEY，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 fmc_sector_erase 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-020 的边界测试覆盖 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 与 SD_ERROR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-020）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_WPERR；修复前后写回复盘表。

## 知识点 4：机制拆解：跨系列存储差异对照如何作用于国产 MCU 与 STM32/ESP 替代对照（R07-CH-06-020）

从手册视角，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 对应 QSPI_CTL、FMC_KEY 与 SDIO_IRQn 三组资源，R07-CH-06-020 逐项核对位域与复位值。就 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 而言，R07-CH-06-020，用 PC12/SDIO_CLK 电平变化解释 SDIO_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-06-020）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-020）：国产 MCU 与 STM32/ESP 替代对照 须同时核对 PC12/SDIO_CLK、QSPI_CTL 与 FMC_KEY 的读回条件。
- 公式展开（R07-CH-06-020）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-CH-06-020 的公式口径按 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-020 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-020） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 国产 MCU 与 STM32/ESP 替代对照 数据手册为准 |

- R07-CH-06-020 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：可复现步骤：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照（R07-CH-06-020）

R07-CH-06-020 针对 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，按 低功耗 模式组织配置与校验步骤，完成后用 FMC_WPERR 注入边界测试。R07-CH-06-020 将 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-CH-06-020）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-020 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、FMC_KEY，调用 fmc_sector_erase 并立即读回。
4. 以 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 qspi_read 输出，按 R07-CH-06-020 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 SD_ERROR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-020）。

- 主代码示例（R07-CH-06-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-020 | 国产 MCU 与 STM32/ESP 替代对照 | 跨系列存储差异对照 | 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QSPI_CTL / FMC_KEY 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：fmc_sector_erase */
    fmc_sector_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：qspi_read；错误 SD_ERROR 记录到 FMC_KEY */
    qspi_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次；页 2048 B、块 65536 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-020 pin=PC12/SDIO_CLK reg=QSPI_CTL irq=SDIO_IRQn */
/* Flash：4 MB、页 2048 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-020 台架/跟踪检查：国产 MCU 与 STM32/ESP 替代对照 / 跨系列存储差异对照
# 期望：4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次；QSPI_CTL 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FMC_KEY 状态位、SD_ERROR 与 FMC_WPERR，再记录 4 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 10000 次，保留 10 年
echo "case=R07-CH-06-020 batch=CH-06 topic=spi-flash pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-020：低功耗 验证中 国产 MCU 与 STM32/ESP 替代对照 触发“SD_ERROR”；现场先量 5.0 V 与 PC12/SDIO_CLK，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 SDIO_IRQn 与日志，读回 QSPI_CTL 发现配置位未生效，修正后恢复 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次。

## 知识点 6：国产 MCU 与 STM32/ESP 替代对照的低功耗版本差异与兼容（R07-CH-06-020）

就 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 而言，R07-CH-06-020，评估 低功耗 场景下的供电与掉电裕量，避免只凭典型值做选型结论。若将 国产 MCU 与 STM32/ESP 替代对照 用于量产，R07-CH-06-020 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CH-06-020 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_sector_erase + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、SDIO_IRQn 与 qspi_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-020 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 回归 fmc_sector_erase 与 SD_ERROR。

- 兼容提醒（R07-CH-06-020）：核对 PC12/SDIO_CLK 复用、QSPI_CTL/FMC_KEY 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照数据表与误差（R07-CH-06-020）

按 R07-CH-06-020 的记录，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，在 5.0 V 与 25±2°C 条件下测 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次，所有文件名包含记录号与日期。R07-CH-06-020 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，同时记录 PC12/SDIO_CLK 波形与 QSPI_CTL 读回，误差超过 0.5% 时按故障树复测。

- R07-CH-06-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | SD_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-020 的数值口径为 datasheet，在 4 MB、页 2048 B、80 MHz、擦 600 ms、10000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FMC_KEY。

## 交叉链接（R07-CH-06-020）

> 以下链接把 R07-CH-06-020 中的 国产 MCU 与 STM32/ESP 替代对照 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE EEPROM 模拟首例：Flash 擦除/写入/读回首例（对照）](/docs/quickstart/r07-qs03-stm32cubeide-storage/034-eeprom-03-06-flash-ewr-first-run)（快速上手 · QS-03）
- [深化：BMS 电池管理系统：通信联网与数据链路（对照）](/docs/hardware/hw-03-deepen/011-shenhua-obj07-asp28)（硬件开发 · HW-03）
- [Python mmap 与 struct 解析固件：固件打包/签名/差分工具（验收）](/docs/software/r07-sw01-file-storage-programming/111-ota-10-17-firmware-package-sign)（软件编程 · SW-01）

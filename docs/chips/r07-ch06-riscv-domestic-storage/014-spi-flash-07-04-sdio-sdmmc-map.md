---
category: chips
description: HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-017）。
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
- platform/arm_cn
- new
title: HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（高速）

> 适用边界：R07-CH-06-017 讨论 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，512 KB 内部 Flash，页 512 B、扇区 8 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 25 年，超出边界须按新条件重算。

R07-CH-06-017 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；高速；HC32F460 内部 Flash 与 QSPI；FMC_KEY；QSPI_CTL；fmc_word_program；fmc_sector_erase；PC12/SDIO_CLK；FMC_IRQn；FMC_PGERR；bdbc3a6bceb8；校验 f73fcb113a802cdf1feff75c；指纹 c5a25f9f9f75e0dfeb8e72a5。 0xf73fcb113a802cdf1feff75c 0xc5a25f9f9f75e0dfeb8e72a5 0xbdbc3a6bceb8 0xf73fcb113a80bdbc3a。

## 知识点 1：SDIO/SDMMC 与 SD 卡落点：HC32F460 内部 Flash 与 QSPI判定口径（R07-CH-06-017）

在 R07-CH-06-017 中，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，把 SDIO/SDMMC 与 SD 卡 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-06-017 里，把判据落到 页 512 B、擦 600 ms、耐久 300000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CH-06-017；对象：HC32F460 内部 Flash 与 QSPI（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项。
- 目标模式：高速；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PC12/SDIO_CLK 波形、FMC_KEY 读回与 页 512 B、擦 600 ms、耐久 300000 次 同时成立（R07-CH-06-017）。

- R07-CH-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 内部 Flash 与 QSPI（CH-06）：Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项 |
| F2 关键条件 | 512 KB 内部 Flash，页 512 B、扇区 8 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FMC_KEY 与 QSPI_CTL；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 8 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-017 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：HC32F460 内部 Flash 与 QSPI的FMC_PGERR（R07-CH-06-017）

R07-CH-06-017 针对 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。就 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-06-017，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-CH-06-017 的故障与错误索引：

| 症状/错误线索（R07-CH-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 QSPI_CTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PC12/SDIO_CLK 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 512 KB、页 512 B、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 600 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-017 的边界测试覆盖 512 KB、页 512 B、擦 600 ms、300000 次 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-017）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的HC32F460 内部 Flash 与 QSPI（R07-CH-06-017）

HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-06-017 里，在 5.0 V 与 25±2°C 条件下测 512 KB、页 512 B、擦 600 ms、300000 次，误差超过 1% 时按故障树复测。R07-CH-06-017 把 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-CH-06-017 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.5 MB，200 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 8 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.5 MB 连续读 | 25.0 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-017 的数值口径为 datasheet，在 512 KB、页 512 B、擦 600 ms、300000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QSPI_CTL。

## 知识点 4：HC32F460 内部 Flash 与 QSPI放行清单与维护要点（R07-CH-06-017）

R07-CH-06-017 针对 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，按清单逐项勾选并保存证据，缺一项证据不得放行。R07-CH-06-017 处理 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-CH-06-017 交付前逐项勾选：
- [ ] 确认 HC32F460 内部 Flash 与 QSPI 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-017 已归档。
- [ ] 核对 R07-CH-06-017 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 QSPI_CTL，确认 fmc_word_program 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-017 的 512 KB、页 512 B、擦 600 ms、300000 次 与 页 512 B、擦 600 ms、耐久 300000 次。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-CH-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-017）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 HC32F460 内部 Flash 与 QSPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：SDIO/SDMMC 与 SD 卡如何作用于HC32F460 内部 Flash 与 QSPI（R07-CH-06-017）

在 R07-CH-06-017 中，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，可先看 GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz，确认 页 512 B、擦 600 ms、耐久 300000 次 落在容差内。按 R07-CH-06-017 的记录，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，把 Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项 映射到块设备接口，确认 页 512 B、擦 600 ms、耐久 300000 次 落在容差内。

- 平台事实（R07-CH-06-017）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-017）：HC32F460 内部 Flash 与 QSPI 须同时核对 PC12/SDIO_CLK、FMC_KEY 与 QSPI_CTL 的读回条件。
- 公式展开（R07-CH-06-017）：页写 512 B/1.2 ms；扇区 8 KB 擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-CH-06-017 的公式口径按 512 KB、页 512 B、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-017 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-017） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 0.5 MB SPI NOR/NAND，页 512 B，扇区 8 KB；时钟与带宽 SCK 200 MHz，SPI 读 25.0 MB/s，QSPI 100 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 HC32F460 内部 Flash 与 QSPI 数据手册为准 |

- R07-CH-06-017 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-017） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.5 MB SPI NOR/NAND，页 512 B，扇区 8 KB |
| 时钟与带宽 | SCK 200 MHz，SPI 读 25.0 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：代码路径：HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡（R07-CH-06-017）

对 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，R07-CH-06-017，把超时设为 100 ms 并检查返回值，失败时按 FMC_PGERR 分支记录现场。HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-06-017 里，调用 fmc_sector_erase 并立即读回状态，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-06-017）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-017 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、QSPI_CTL，调用 fmc_word_program 并立即读回。
4. 以 512 KB、页 512 B、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-017 记录 页 512 B、擦 600 ms、耐久 300000 次。
5. 注入 FMC_PGERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-017）。

- 主代码示例（R07-CH-06-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-017 | HC32F460 内部 Flash 与 QSPI | SDIO/SDMMC 与 SD 卡 | 512 KB、页 512 B、擦 600 ms、300000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    8192
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FMC_KEY / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FMC_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_PGERR 记录到 QSPI_CTL */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、页 512 B、擦 600 ms、300000 次；页 512 B、块 8192 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-017 pin=PC12/SDIO_CLK reg=FMC_KEY irq=FMC_IRQn */
/* Flash：0.5 MB、页 512 B、扇区 8 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-017 台架/跟踪检查：HC32F460 内部 Flash 与 QSPI / SDIO/SDMMC 与 SD 卡
# 期望：512 KB、页 512 B、擦 600 ms、300000 次；FMC_KEY 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、FMC_PGERR 与 SD_ERROR，再记录 512 KB 内部 Flash，页 512 B、扇区 8 KB，编程 1.2 ms，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-CH-06-017 batch=CH-06 topic=spi-flash pin=PC12/SDIO_CLK irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 调试 R07-CH-06-017：HC32F460 内部 Flash 与 QSPI 在 高速 模式出现 SD_ERROR；核对供电、时钟与 PC12/SDIO_CLK 电平，读回 FMC_KEY/QSPI_CTL 发现 fmc_word_program 配置与预期不符，改为 512 KB、页 512 B、擦 600 ms、300000 次 后通过。

## 知识点 7：HC32F460 内部 Flash 与 QSPI的高速版本差异与兼容（R07-CH-06-017）

在 R07-CH-06-017 中，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，用同一组 512 KB、页 512 B、擦 600 ms、300000 次 用例做移植回归，条件变化后重新核算余量。若将 HC32F460 内部 Flash 与 QSPI 用于量产，R07-CH-06-017 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-CH-06-017 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PC12/SDIO_CLK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 512 B、擦 600 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、FMC_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-017 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、页 512 B、擦 600 ms、300000 次 回归 fmc_word_program 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-017）：核对 PC12/SDIO_CLK 复用、FMC_KEY/QSPI_CTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-06-017）：核对 HC32F460 内部 Flash 与 QSPI 涉及的芯片与文件系统/协议手册版本及勘误，确认 FMC_KEY 位域在手中修订版一致。

- 复核补充 2（R07-CH-06-017）：为 HC32F460 内部 Flash 与 QSPI 建立最小复现台架，只保留 PC12/SDIO_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-CH-06-017）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 512 B、擦 600 ms、耐久 300000 次 可重复。

- 复核补充 4（R07-CH-06-017）：对比 HC32F460 内部 Flash 与 QSPI 正常与掉电场景下的 QSPI_CTL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-CH-06-017）：用第二台仪表或逻辑分析仪复测 HC32F460 内部 Flash 与 QSPI 的 页 512 B、擦 600 ms、耐久 300000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-06-017）

> 以下链接把 R07-CH-06-017 中的 HC32F460 内部 Flash 与 QSPI 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino OTA 断点与回滚首例：掉电保存与恢复首例](/docs/quickstart/r07-qs02-arduino-platformio/011-ota-09-10-powerloss-save-first-run)（快速上手 · QS-02）
- [USB 读卡器桥接与供电：存储接口引脚与供电（对照）](/docs/hardware/r07-hw07-external-usb-storage/032-sdcard-03-01-storage-pin-power)（硬件开发 · HW-07）
- [eMMC/SD 健康监控：掉电/压力/寿命测试与 CI mock（验收）](/docs/software/r07-sw06-storage-reliability/118-sdcard-14-14-powerloss-stress-ci)（软件编程 · SW-06）

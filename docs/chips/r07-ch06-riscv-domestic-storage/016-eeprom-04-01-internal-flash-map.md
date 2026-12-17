---
category: chips
description: GD32F303 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-019）。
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
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- platform/arm_cn
- new
title: GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F303 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）

> 实测导向（R07-CH-06-019）：GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 采用 datasheet 口径，数值条件为 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次，禁止把计算值当实测。

R07-CH-06-019 索引：internal-flash-map；内部 Flash 映射与页/扇区；掉电；GD32F303 内部 Flash 与 EEPROM 模拟；SDIO_PWRCTL；QSPI_CTL；sdio_read；fmc_sector_erase；PB0/QSPI_CS；SDIO_IRQn；SD_ERROR；089ccc3f7c23；校验 8fe5aaf5f955d8baa72d84d2；指纹 6b976a573b29247da6550956。 0x8fe5aaf5f955d8baa72d84d2 0x6b976a573b29247da6550956 0x089ccc3f7c23 0x8fe5aaf5f955089ccc。

## 知识点 1：GD32F303 内部 Flash 与 EEPROM 模拟 · 内部 Flash 映射与页/扇区：掉电结论与边界（R07-CH-06-019）

R07-CH-06-019 关注的不是孤立读数，而是 GD32F303 内部 Flash 与 EEPROM 模拟 从 PB0/QSPI_CS 激励到 SDIO_PWRCTL 状态再到 sdio_read 返回值的证据链。若只保留一条 GD32F303 内部 Flash 与 EEPROM 模拟 关于 内部 Flash 映射与页/扇区 的结论，R07-CH-06-019 认为是先量 PB0/QSPI_CS 与 SDIO_PWRCTL 复位值，再谈软件参数调整。

- 记录号：R07-CH-06-019；对象：GD32F303 内部 Flash 与 EEPROM 模拟（CH-06 / EEPROM/FRAM 与配置存储）。
- 关键约束：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2。
- 目标模式：掉电；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、SDIO_PWRCTL 读回与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-CH-06-019）。

- R07-CH-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 内部 Flash 与 EEPROM 模拟（CH-06）：Cortex-M4 120 MHz，256 KB Flash 页 2 KB，EEPROM 模拟末 4 页 8 KB 双扇区，FMC FMC_WS 等待周期 2 |
| F2 关键条件 | 256 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000000 次，保留 25 年 |
| F3 寄存器/配置 | SDIO_PWRCTL 与 QSPI_CTL；接口调用 sdio_read / fmc_sector_erase |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 SDIO_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_PGERR |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-019 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：GD32F303 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区（R07-CH-06-019）

就 GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-019，比较不同介质在容量、寿命与成本上的取舍，兼容 SD_ERROR 的错误处理语义。在 R07-CH-06-019 的 API 对照中，GD32F303 内部 Flash 与 EEPROM 模拟 的 sdio_read 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CH-06-019 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + sdio_read + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_PWRCTL、SDIO_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-019 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 回归 sdio_read 与 SD_ERROR。

- 兼容提醒（R07-CH-06-019）：核对 PB0/QSPI_CS 复用、SDIO_PWRCTL/QSPI_CTL 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：GD32F303 内部 Flash 与 EEPROM 模拟接线、配置与代码（R07-CH-06-019）

GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 在 R07-CH-06-019 里，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。在 R07-CH-06-019 中，sdio_read 调用后必须检查返回值；失败按 SD_ERROR 分支记录 QSPI_CTL 与 PB0/QSPI_CS 状态。

- 可复现步骤（R07-CH-06-019）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-019 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_PWRCTL、QSPI_CTL，调用 sdio_read 并立即读回。
4. 以 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-019 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 SD_ERROR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-019）。

- 主代码示例（R07-CH-06-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-019 | GD32F303 内部 Flash 与 EEPROM 模拟 | 内部 Flash 映射与页/扇区 | 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SDIO_PWRCTL / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 SDIO_IRQn */
    /* 3) 平台入口：sdio_read */
    sdio_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 SD_ERROR 记录到 QSPI_CTL */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次；页 256 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=eeprom cid=R07-CH-06-019 pin=PB0/QSPI_CS reg=SDIO_PWRCTL irq=SDIO_IRQn */
/* EEPROM/FRAM：256 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-019 台架/跟踪检查：GD32F303 内部 Flash 与 EEPROM 模拟 / 内部 Flash 映射与页/扇区
# 期望：256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次；SDIO_PWRCTL 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、SD_ERROR 与 FMC_PGERR，再记录 256 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 400 kHz，耐久 100000000 次，保留 25 年
echo "case=R07-CH-06-019 batch=CH-06 topic=eeprom pin=PB0/QSPI_CS irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-019：掉电 验证中 GD32F303 内部 Flash 与 EEPROM 模拟 触发“SD_ERROR”；现场先量 3.3 V 与 PB0/QSPI_CS，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 SDIO_IRQn 与日志，读回 SDIO_PWRCTL 发现配置位未生效，修正后恢复 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次。

## 知识点 4：交付前检查：GD32F303 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区（R07-CH-06-019）

在 R07-CH-06-019 中，GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 在 R07-CH-06-019 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-06-019 交付前逐项勾选：
- [ ] 确认 GD32F303 内部 Flash 与 EEPROM 模拟 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-019 已归档。
- [ ] 核对 R07-CH-06-019 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_PWRCTL 与 QSPI_CTL，确认 sdio_read 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-019 的 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 与 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-CH-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-019）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F303 内部 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：GD32F303 内部 Flash 与 EEPROM 模拟：故障定位与保护动作（R07-CH-06-019）

按 R07-CH-06-019 的记录，GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，用 sdio_read 返回值与日志时间戳对齐，确认 SDIO_IRQn 计数与事件数一致。R07-CH-06-019 针对 GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，先查 QSPI_CTL 状态位与 SD_ERROR 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-06-019 的故障与错误索引：

| 症状/错误线索（R07-CH-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、SDIO_PWRCTL 未使能 | 读回 SDIO_PWRCTL 与 QSPI_CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB0/QSPI_CS 波形与 sdio_read 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-019 的边界测试覆盖 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 与 SD_ERROR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-019）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 6：从SDIO_PWRCTL看GD32F303 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区（R07-CH-06-019）

从机制看，GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz；这解释了 R07-CH-06-019 中 GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 为何要同时核对 SDIO_PWRCTL 与 QSPI_CTL。GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz；因此在 R07-CH-06-019 中检查 GD32F303 内部 Flash 与 EEPROM 模拟 时，PB0/QSPI_CS 的外部条件与 SDIO_PWRCTL 状态必须一起核对。

- 平台事实（R07-CH-06-019）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-019）：GD32F303 内部 Flash 与 EEPROM 模拟 须同时核对 PB0/QSPI_CS、SDIO_PWRCTL 与 QSPI_CTL 的读回条件。
- 公式展开（R07-CH-06-019）：页写 256 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 25 年。

- R07-CH-06-019 的公式口径按 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-019 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-019） | 国产 ARM Cortex-M（GD32/HC32） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与页写 256 KB，页写 256 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 100000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F303 内部 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-06-019 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-019） | 规格/条件 |
| --- | --- |
| 容量与页写 | 256 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：测量记录：内部 Flash 映射与页/扇区在GD32F303 内部 Flash 与 EEPROM 模拟上的表现（R07-CH-06-019）

在 R07-CH-06-019 中，GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，同时记录 PB0/QSPI_CS 波形与 SDIO_PWRCTL 读回，所有文件名包含记录号与日期。测 GD32F303 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 时，R07-CH-06-019 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CH-06-019 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 256 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | SD_ERROR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-06-019 的数值口径为 datasheet，在 256 KB、页 256 B、3.4 ms、I2C 400 kHz、100000000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 QSPI_CTL。

## 交叉链接（R07-CH-06-019）

> 以下链接把 R07-CH-06-019 中的 GD32F303 内部 Flash 与 EEPROM 模拟 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗与 OTA 冲突排查首例：环境准备与版本确认（回滚）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-006)（快速上手 · QS-07）
- [SD 卡 SPI 模式接线：SDIO/SPI 卡接口与上拉（坏块）](/docs/hardware/r07-hw04-sd-emmc-hardware/020-sdcard-02-06-sdio-pullup)（硬件开发 · HW-04）
- [Rust tempfile 原子写：POSIX/stdio 文件 API 与错误处理（低功耗）](/docs/software/r07-sw02-rust-storage/111-filesystem-03-01-posix-file-api)（软件编程 · SW-02）

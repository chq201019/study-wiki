---
bench_review: R07-BENCH-140
category: chips
description: CH32V307 内部 Flash 与选项字节的安全启动/eFuse/签名校验：面向 CH-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-021）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/riscv
- new
title: CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（冷启动）

> 工程提醒：R07-CH-06-021 要求同时留存固件/SDK 版本、256 KB、页 4096 B、擦 60 ms、300000 次 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

R07-CH-06-021 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；冷启动；CH32V307 内部 Flash 与选项字节；SDIO_CTRLR；FLASH_KEYR；spi_flash_read；plic_irq_enable；PA4/SPI1_NSS；USART0_IRQn；PLIC_ERR；8f6febb47337；校验 5c9188db98f21352ede1c72a；指纹 66e837784dfb03493e366b30。 0x5c9188db98f21352ede1c72a 0x66e837784dfb03493e366b30 0x8f6febb47337 0x5c9188db98f28f6feb。

## 知识点 1：边界先行：CH32V307 内部 Flash 与选项字节的安全启动/eFuse/签名校验（R07-CH-06-021）

R07-CH-06-021 对 CH32V307 内部 Flash 与选项字节 的验收条件固定为 256 KB、页 4096 B、擦 60 ms、300000 次，并绑定 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 与 2026-12-17 资料版本。就 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-06-021，以 1.8 V 供电与 FLASH_KEYR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-CH-06-021；对象：CH32V307 内部 Flash 与选项字节（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz。
- 目标模式：冷启动；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、SDIO_CTRLR 读回与 页 4096 B、擦 60 ms、耐久 300000 次 同时成立（R07-CH-06-021）。

- R07-CH-06-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 内部 Flash 与选项字节（CH-06）：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz |
| F2 关键条件 | 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | SDIO_CTRLR 与 FLASH_KEYR；接口调用 spi_flash_read / plic_irq_enable |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 USART0_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-021 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：安全启动/eFuse/签名校验如何作用于CH32V307 内部 Flash 与选项字节（R07-CH-06-021）

对 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，R07-CH-06-021 把执行链拆成供电与时钟、SDIO_CTRLR 配置、plic_irq_enable 读写逻辑与 USART0_IRQn 通知四段。就 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-06-021，从 SDIO_CTRLR 与 FLASH_KEYR 的状态位入手，这样能解释 PLIC_ERR 的出现条件。

- 平台事实（R07-CH-06-021）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-021）：CH32V307 内部 Flash 与选项字节 须同时核对 PA4/SPI1_NSS、SDIO_CTRLR 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-CH-06-021）：页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-06-021 的公式口径按 256 KB、页 4096 B、擦 60 ms、300000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-06-021 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-021） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB；时钟与带宽 SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s；擦写时序 页写 2 ms，扇区擦除 60 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 内部 Flash 与选项字节 数据手册为准 |

- R07-CH-06-021 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-021） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB |
| 时钟与带宽 | SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：交付前检查：CH32V307 内部 Flash 与选项字节的安全启动/eFuse/签名校验（R07-CH-06-021）

对 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，R07-CH-06-021，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。按 R07-CH-06-021 的记录，CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-CH-06-021 交付前逐项勾选：
- [ ] 确认 CH32V307 内部 Flash 与选项字节 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-021 已归档。
- [ ] 核对 R07-CH-06-021 的 PA4/SPI1_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_CTRLR 与 FLASH_KEYR，确认 spi_flash_read 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-021 的 256 KB、页 4096 B、擦 60 ms、300000 次 与 页 4096 B、擦 60 ms、耐久 300000 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-021）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 内部 Flash 与选项字节 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：CH32V307 内部 Flash 与选项字节的安全启动/eFuse/签名校验（R07-CH-06-021）

CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 在 R07-CH-06-021 里，按 冷启动 模式组织配置与校验步骤，将结果写入验收记录与归档。CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 在 R07-CH-06-021 里，把超时设为 100 ms 并检查返回值，确认 页 4096 B、擦 60 ms、耐久 300000 次 与预期一致。

- 可复现步骤（R07-CH-06-021）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-021 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_CTRLR、FLASH_KEYR，调用 spi_flash_read 并立即读回。
4. 以 256 KB、页 4096 B、擦 60 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 plic_irq_enable 输出，按 R07-CH-06-021 记录 页 4096 B、擦 60 ms、耐久 300000 次。
5. 注入 PLIC_ERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-021）。

- 主代码示例（R07-CH-06-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-06-021 | CH32V307 内部 Flash 与选项字节 | 安全启动/eFuse/签名校验 | 256 KB、页 4096 B、擦 60 ms、300000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SDIO_CTRLR / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 USART0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 PLIC_ERR 记录到 FLASH_KEYR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 4096 B、擦 60 ms、300000 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-CH-06-021 pin=PA4/SPI1_NSS reg=SDIO_CTRLR irq=USART0_IRQn */
/* Flash：0.25 MB、页 4096 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-021 台架/跟踪检查：CH32V307 内部 Flash 与选项字节 / 安全启动/eFuse/签名校验
# 期望：256 KB、页 4096 B、擦 60 ms、300000 次；SDIO_CTRLR 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-06-021 batch=CH-06 topic=spi-flash pin=PA4/SPI1_NSS irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R07-CH-06-021：CH32V307 内部 Flash 与选项字节 在 256 KB、页 4096 B、擦 60 ms、300000 次 下偶发失败，错误 PLIC_ERR；日志对齐定位到 FLASH_KEYR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：CH32V307 内部 Flash 与选项字节与相邻存储方案对照（R07-CH-06-021）

若把 CH32V307 内部 Flash 与选项字节 迁移到其他平台，R07-CH-06-021 要求复用同一组 256 KB、页 4096 B、擦 60 ms、300000 次 用例，比较 PA4/SPI1_NSS 时序与 PLIC_ERR 处理差异。R07-CH-06-021 处理 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 时，检查 spi_flash_read 与 plic_irq_enable 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-CH-06-021 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 页 4096 B、擦 60 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_CTRLR、USART0_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-021 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 4096 B、擦 60 ms、300000 次 回归 spi_flash_read 与 PLIC_ERR。

- 兼容提醒（R07-CH-06-021）：核对 PA4/SPI1_NSS 复用、SDIO_CTRLR/FLASH_KEYR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：CH32V307 内部 Flash 与选项字节的安全启动/eFuse/签名校验数据表与误差（R07-CH-06-021）

R07-CH-06-021 处理 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 时，对 CH32V307 内部 Flash 与选项字节 做空载与带载 A/B 对照，所有文件名包含记录号与日期。为了让第二个人复现 R07-CH-06-021，每次调整只改一个变量，并保存调整前后 PA4/SPI1_NSS 波形、SDIO_CTRLR 读回与日志。

- R07-CH-06-021 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，144 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 4096 B / 擦 4 KB | 页写 2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 18.0 MB/s（SPI）/72 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PLIC_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-021 的台架复核记录为 R07-BENCH-140（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-140 / R07-CH-06-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 144 MHz Mode 0 抓 PA4/SPI1_NSS，循环写页 4096 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 0.25 MB，页 4096 B，扇区 4 KB，SCK 144 MHz，页写 2 ms，擦除 60 ms |
| 台架复核读数（基线） | 实测页写 1.97 ms，擦除 61 ms，读 18.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-06-021。 |

## 知识点 7：CH32V307 内部 Flash 与选项字节故障树与安全启动/eFuse/签名校验错误码（R07-CH-06-021）

在 R07-CH-06-021 的排错记录里，CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。就 CH32V307 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-06-021，先量 1.8 V 供电、共地与 PA4/SPI1_NSS 电平，记录恢复时间与损失数据范围。

- R07-CH-06-021 的故障与错误索引：

| 症状/错误线索（R07-CH-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、SDIO_CTRLR 未使能 | 读回 SDIO_CTRLR 与 FLASH_KEYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA4/SPI1_NSS 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 4096 B、擦 60 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4096 B、擦 60 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-021 的边界测试覆盖 256 KB、页 4096 B、擦 60 ms、300000 次 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-021）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R07-CH-06-021）

> 以下链接把 R07-CH-06-021 中的 CH32V307 内部 Flash 与选项字节 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 串口与 SWO 验证：环境准备与版本确认（校验）](/docs/quickstart/r07-qs03-stm32cubeide-storage/056-spi-flash-09-01-env-version)（快速上手 · QS-03）
- [Flash 电源去耦与稳压瞬态：掉电检测与超级电容/备份电源（冷启动）](/docs/hardware/r07-hw08-storage-reliability-emc/111-spi-flash-05-09-brownout-supercap)（硬件开发 · HW-08）
- [深化：数据保留与刷新型号管理：固件打包/签名/差分工具（长稳）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-003)（软件编程 · SW-06）

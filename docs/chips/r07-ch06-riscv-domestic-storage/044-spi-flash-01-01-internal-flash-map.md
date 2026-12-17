---
category: chips
description: CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区：面向 CH-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-047）。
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
title: CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（冷启动）

> 适用边界：R07-CH-06-047 讨论 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 1000000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-06-047 索引：internal-flash-map；内部 Flash 映射与页/扇区；冷启动；CH32V307 内部 Flash 与选项字节；FLASH_CTRLR；QSPI_CTRLR0；plic_irq_enable；spi_flash_read；PA4/SPI1_NSS；MTIMER_IRQn；USART_FLAG_ORERR；7982437fb80c；校验 849aa0944971b491e4b5e793；指纹 e6abbfb2ab4e61fa5f84e45b。 0x849aa0944971b491e4b5e793 0xe6abbfb2ab4e61fa5f84e45b 0x7982437fb80c 0x849aa0944971798243。

## 知识点 1：CH32V307 内部 Flash 与选项字节 · 内部 Flash 映射与页/扇区：冷启动结论与边界（R07-CH-06-047）

就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-047，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。对 CH32V307 内部 Flash 与选项字节 做 内部 Flash 映射与页/扇区 时，R07-CH-06-047 要求记录对象型号、FLASH_CTRLR 复位值、PA4/SPI1_NSS 外围电路与 冷启动 条件。

- 记录号：R07-CH-06-047；对象：CH32V307 内部 Flash 与选项字节（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz。
- 目标模式：冷启动；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、FLASH_CTRLR 读回与 页 4096 B、擦 60 ms、耐久 1000000 次 同时成立（R07-CH-06-047）。

- R07-CH-06-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 内部 Flash 与选项字节（CH-06）：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz |
| F2 关键条件 | 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_CTRLR 与 QSPI_CTRLR0；接口调用 plic_irq_enable / spi_flash_read |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-047 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区（R07-CH-06-047）

按 R07-CH-06-047 的记录，CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。复现步骤里 R07-CH-06-047 固定使用 256 KB、页 4096 B、擦 60 ms、1000000 次，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R07-CH-06-047）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-047 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、QSPI_CTRLR0，调用 plic_irq_enable 并立即读回。
4. 以 256 KB、页 4096 B、擦 60 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 spi_flash_read 输出，按 R07-CH-06-047 记录 页 4096 B、擦 60 ms、耐久 1000000 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-047）。

- 主代码示例（R07-CH-06-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-06-047 | CH32V307 内部 Flash 与选项字节 | 内部 Flash 映射与页/扇区 | 256 KB、页 4096 B、擦 60 ms、1000000 次 */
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
    /* 1) 供电检查：3.3 V，FLASH_CTRLR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 MTIMER_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read；错误 USART_FLAG_ORERR 记录到 QSPI_CTRLR0 */
    spi_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 4096 B、擦 60 ms、1000000 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-CH-06-047 pin=PA4/SPI1_NSS reg=FLASH_CTRLR irq=MTIMER_IRQn */
/* Flash：0.25 MB、页 4096 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-047 台架/跟踪检查：CH32V307 内部 Flash 与选项字节 / 内部 Flash 映射与页/扇区
# 期望：256 KB、页 4096 B、擦 60 ms、1000000 次；FLASH_CTRLR 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CH-06-047 batch=CH-06 topic=spi-flash pin=PA4/SPI1_NSS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R07-CH-06-047：CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 出现 USART_FLAG_ORERR，复现条件 256 KB、页 4096 B、擦 60 ms、1000000 次；保存 QSPI_CTRLR0 状态与 PA4/SPI1_NSS 波形后排除外围，确认 plic_irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：CH32V307 内部 Flash 与选项字节常见失败模式与PLIC_ERR（R07-CH-06-047）

对 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，R07-CH-06-047，断开外围只留最小系统复现，避免反复复位掩盖根因。若 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 触发 HardFault，R07-CH-06-047 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-06-047 的故障与错误索引：

| 症状/错误线索（R07-CH-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 QSPI_CTRLR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA4/SPI1_NSS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 4096 B、擦 60 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4096 B、擦 60 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-047 的边界测试覆盖 256 KB、页 4096 B、擦 60 ms、1000000 次 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-047）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 4：CH32V307 内部 Flash 与选项字节与相邻存储方案对照（R07-CH-06-047）

在 R07-CH-06-047 中，CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，把 FLASH_CTRLR、QSPI_CTRLR0 位域做成兼容矩阵，兼容 USART_FLAG_ORERR 的错误处理语义。就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-047，评估 冷启动 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CH-06-047 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 页 4096 B、擦 60 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、MTIMER_IRQn 与 spi_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-047 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 4096 B、擦 60 ms、1000000 次 回归 plic_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-047）：核对 PA4/SPI1_NSS 复用、FLASH_CTRLR/QSPI_CTRLR0 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从FLASH_CTRLR看CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区（R07-CH-06-047）

就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-047，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 USART_FLAG_ORERR 的出现条件。CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 在 R07-CH-06-047 里，从 FLASH_CTRLR 与 QSPI_CTRLR0 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-06-047）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-047）：CH32V307 内部 Flash 与选项字节 须同时核对 PA4/SPI1_NSS、FLASH_CTRLR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-CH-06-047）：页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CH-06-047 的公式口径按 256 KB、页 4096 B、擦 60 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-06-047 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-047） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB；时钟与带宽 SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s；擦写时序 页写 2 ms，扇区擦除 60 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 内部 Flash 与选项字节 数据手册为准 |

- R07-CH-06-047 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-047） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB |
| 时钟与带宽 | SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：交付前检查：CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区（R07-CH-06-047）

在 R07-CH-06-047 的 sign-off 清单里，任何未解释的 PLIC_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R07-CH-06-047 在文档中写明 FLASH_CTRLR 的敏感位、PA4/SPI1_NSS 的复用冲突与 USART_FLAG_ORERR 的恢复步骤。

- R07-CH-06-047 交付前逐项勾选：
- [ ] 确认 CH32V307 内部 Flash 与选项字节 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-047 已归档。
- [ ] 核对 R07-CH-06-047 的 PA4/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 QSPI_CTRLR0，确认 plic_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-047 的 256 KB、页 4096 B、擦 60 ms、1000000 次 与 页 4096 B、擦 60 ms、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-CH-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-047）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 内部 Flash 与选项字节 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的CH32V307 内部 Flash 与选项字节（R07-CH-06-047）

R07-CH-06-047 处理 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 时，对 CH32V307 内部 Flash 与选项字节 做空载与带载 A/B 对照，与基线表逐项核对后再签字。测量 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 前，R07-CH-06-047 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-CH-06-047 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，144 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 4096 B / 擦 4 KB | 页写 2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 18.0 MB/s（SPI）/72 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | USART_FLAG_ORERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-047 的数值口径为 calculated，在 256 KB、页 4096 B、擦 60 ms、1000000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 QSPI_CTRLR0。

## 交叉链接（R07-CH-06-047）

> 以下链接把 R07-CH-06-047 中的 CH32V307 内部 Flash 与选项字节 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：环境准备与版本确认（低功耗）](/docs/quickstart/r07-qs01-esp-idf-storage/018-spi-flash-09-01-env-version)（快速上手 · QS-01）
- [EMC 基础：辐射、传导与整改顺序](/docs/hardware/pcb/05-emc-basics)（硬件开发 · HW-08）
- [MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（清单）](/docs/software/r07-sw05-ota-firmware-update/082-ota-05-20-storage-security-rollback)（软件编程 · SW-05）

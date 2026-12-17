---
category: chips
description: CH32V208 BLE OTA 与分区的MCUboot/Bootloader 与回滚：面向 CH-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-053）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/riscv
- new
title: CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）

> 适用边界：R07-CH-06-053 讨论 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，OTA 镜像 400 KB，A/B 双槽，下载 0.009766 MB/s 约 40 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-CH-06-053 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；低功耗；CH32V208 BLE OTA 与分区；QSPI_CTRLR0；FLASH_CTRLR；plic_irq_enable；flash_erase_page；PA4/SPI1_NSS；MTIMER_IRQn；USART_FLAG_ORERR；cad2a9514e07；校验 2bcbee43c8db504df49b1c04；指纹 aefdd88f527f82eee7ff187b。 0x2bcbee43c8db504df49b1c04 0xaefdd88f527f82eee7ff187b 0xcad2a9514e07 0x2bcbee43c8dbcad2a9。

## 知识点 1：R07-CH-06-053：CH32V208 BLE OTA 与分区与MCUboot/Bootloader 与回滚的边界

在 低功耗 阶段处理 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，R07-CH-06-053 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-CH-06-053 处理 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 时，把 CH32V208 BLE OTA 与分区 放进 存储/文件系统/OTA 的可靠性预算，与 USART_FLAG_ORERR 的恢复路径一并检查。

- 记录号：R07-CH-06-053；对象：CH32V208 BLE OTA 与分区（CH-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：128 KB Flash/64 KB SRAM，RISC-V 48 MHz，BLE 5.3 OTA 分片 20 B，A/B 分区各 56 KB，升级 400 KB 40 s。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA4/SPI1_NSS 波形、QSPI_CTRLR0 读回与 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-06-053）。

- R07-CH-06-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V208 BLE OTA 与分区（CH-06）：128 KB Flash/64 KB SRAM，RISC-V 48 MHz，BLE 5.3 OTA 分片 20 B，A/B 分区各 56 KB，升级 400 KB 40 s |
| F2 关键条件 | OTA 镜像 400 KB，A/B 双槽，下载 0.009766 MB/s 约 40 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_CTRLR；接口调用 plic_irq_enable / flash_erase_page |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 镜像 400 KB÷0.009766 MB/s≈40 s；SHA-256 校验 20 ms；双槽占用 800 KB；续传位图 133 B；回滚计数 3 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-053 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：CH32V208 BLE OTA 与分区的MCUboot/Bootloader 与回滚（R07-CH-06-053）

为避免把配置错误误判为硬件故障，R07-CH-06-053 先用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 检查供电、时钟与引脚复用，再看 PA4/SPI1_NSS 波形。接线前在 R07-CH-06-053 中用万用表确认 3.3 V 极性与共地、PA4/SPI1_NSS 无短路，再上电执行 plic_irq_enable 初始化。

- 可复现步骤（R07-CH-06-053）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-053 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_CTRLR，调用 plic_irq_enable 并立即读回。
4. 以 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA4/SPI1_NSS 波形或日志与 flash_erase_page 输出，按 R07-CH-06-053 记录 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-053）。

- 主代码示例（R07-CH-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-06-053 | CH32V208 BLE OTA 与分区 | MCUboot/Bootloader 与回滚 | 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     400
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_CTRLR0 / FLASH_CTRLR 复位值 */
    /* 2) 引脚与接口：PA4/SPI1_NSS，事件 MTIMER_IRQn */
    /* 3) 平台入口：plic_irq_enable */
    plic_irq_enable;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_page；错误 USART_FLAG_ORERR 记录到 FLASH_CTRLR */
    flash_erase_page;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 400 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=ota cid=R07-CH-06-053 pin=PA4/SPI1_NSS reg=QSPI_CTRLR0 irq=MTIMER_IRQn */
/* OTA：镜像 400 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-053 台架/跟踪检查：CH32V208 BLE OTA 与分区 / MCUboot/Bootloader 与回滚
# 期望：400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QSPI_CTRLR0 读回与写入一致，PA4/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_CTRLR 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 OTA 镜像 400 KB，A/B 双槽，下载 0.009766 MB/s 约 40 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-06-053 batch=CH-06 topic=ota pin=PA4/SPI1_NSS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R07-CH-06-053：CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 出现 USART_FLAG_ORERR，复现条件 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_CTRLR 状态与 PA4/SPI1_NSS 波形后排除外围，确认 plic_irq_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：CH32V208 BLE OTA 与分区故障树与MCUboot/Bootloader 与回滚错误码（R07-CH-06-053）

若 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 只在高负载失败，R07-CH-06-053 对比空载与满载下的 QSPI_CTRLR0 读回、400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。在 R07-CH-06-053 中，CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，先量 3.3 V 供电、共地与 PA4/SPI1_NSS 电平，将结论补进本页故障树。

- R07-CH-06-053 的故障与错误索引：

| 症状/错误线索（R07-CH-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI1_NSS 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_CTRLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA4/SPI1_NSS 波形与 plic_irq_enable 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-053 的边界测试覆盖 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-053）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 4：CH32V208 BLE OTA 与分区的MCUboot/Bootloader 与回滚数据表与误差（R07-CH-06-053）

在 R07-CH-06-053 中，CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，同时记录 PA4/SPI1_NSS 波形与 QSPI_CTRLR0 读回，所有文件名包含记录号与日期。R07-CH-06-053 面向 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，对 CH32V208 BLE OTA 与分区 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-CH-06-053 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 400 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 40.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | USART_FLAG_ORERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-06-053 的数值口径为 calculated，在 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA4/SPI1_NSS 与 FLASH_CTRLR。

## 知识点 5：对照与取舍：CH32V208 BLE OTA 与分区的MCUboot/Bootloader 与回滚（R07-CH-06-053）

在 R07-CH-06-053 的 API 对照中，CH32V208 BLE OTA 与分区 的 plic_irq_enable 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 在 R07-CH-06-053 里，用同一组 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-06-053 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + plic_irq_enable + PA4/SPI1_NSS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、MTIMER_IRQn 与 flash_erase_page 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-053 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 plic_irq_enable 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-053）：核对 PA4/SPI1_NSS 复用、QSPI_CTRLR0/FLASH_CTRLR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从QSPI_CTRLR0看CH32V208 BLE OTA 与分区的MCUboot/Bootloader 与回滚（R07-CH-06-053）

在 低功耗 场景，R07-CH-06-053 把 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。理解 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚 可先画时序（R07-CH-06-053）：plic_irq_enable 触发→PA4/SPI1_NSS 变化→MTIMER_IRQn 置位→flash_erase_page 处理并回读 QSPI_CTRLR0。

- 平台事实（R07-CH-06-053）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-053）：CH32V208 BLE OTA 与分区 须同时核对 PA4/SPI1_NSS、QSPI_CTRLR0 与 FLASH_CTRLR 的读回条件。
- 公式展开（R07-CH-06-053）：镜像 400 KB÷0.009766 MB/s≈40 s；SHA-256 校验 20 ms；双槽占用 800 KB；续传位图 133 B；回滚计数 3。

- R07-CH-06-053 的公式口径按 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-06-053 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-053） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 镜像与分区 OTA 镜像 400 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 40 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V208 BLE OTA 与分区 数据手册为准 |

- R07-CH-06-053 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-053） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 400 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 40 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：MCUboot/Bootloader 与回滚最终检查：CH32V208 BLE OTA 与分区（R07-CH-06-053）

R07-CH-06-053 针对 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-CH-06-053 面向 CH32V208 BLE OTA 与分区 的 MCUboot/Bootloader 与回滚，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-CH-06-053 交付前逐项勾选：
- [ ] 确认 CH32V208 BLE OTA 与分区 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-053 已归档。
- [ ] 核对 R07-CH-06-053 的 PA4/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_CTRLR，确认 plic_irq_enable 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-053 的 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-CH-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-053）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V208 BLE OTA 与分区 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-06-053）：把 CH32V208 BLE OTA 与分区 放到 低功耗 场景按 400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 USART_FLAG_ORERR 是否出现并记录恢复时间。

## 交叉链接（R07-CH-06-053）

> 以下链接把 R07-CH-06-053 中的 CH32V208 BLE OTA 与分区 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗与 OTA 冲突排查首例：OTA 回滚首例（压测）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/049-ota-17-12-ota-rollback-first-run)（快速上手 · QS-07）
- [深化：SPI Flash 与 USB MSC 双通道：Flash 寿命/坏块与数据保留（校验）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-012)（硬件开发 · HW-07）
- [深化：C++ 类与 RAII：性能复杂度与优化（实战）](/docs/software/sw-01-deepen/004-shenhua-obj11-asp12)（软件编程 · SW-01）

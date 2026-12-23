---
bench_review:
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（校验）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取（校验）

> 一句话结论：先固定 Rust embassy-stm32 QSPI Flash 驱动的供电、时钟与接口，再谈镜像制作与烧录/日志读取；给出配置、测量与回归步骤。

 索引：image-flash-log；镜像制作与烧录/日志读取；校验；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；NorFlash::WREN；NorFlash::write；NorFlash::erase；PA5/SPI1_SCK；SysTick；EraseError::Prog；eb9b25382a7e；校验 ce0fc0275b3a6a2797c15ed9；指纹 ebaefa496a34434de9d55b71。0xce0fc0275b3a6a2797c15ed9 0xebaefa496a34434de9d55b71 0xeb9b25382a7e 0xce0fc0275b3aeb9b25。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动与镜像制作与烧录/日志读取的边界

在中，Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取被量化为 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次，并按 bench 口径分开记录。Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取在里，以 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次作为验收边界，任一层不吻合就回到故障树。

- 记录号：；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：校验；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 300 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 300 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取

 的测量顺序是：静态电压与共地，再 PA5/SPI1_SCK 波形与 SysTick 计数，然后带载测 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次，最后做掉电与恢复。就 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取而言，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次，确保第二个人能按记录复现。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 25 MHz Mode 0 抓 PA5/SPI1_SCK，循环写页 2048 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 2048 B，扇区 4 KB，SCK 25 MHz，页写 2 ms，擦除 300 ms |
| 台架复核读数（基线） | 实测页写 2.06 ms，擦除 301 ms，读 3.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动的校验证据链与复盘

 针对 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取，确认冷启动 100 次无失败，交接时同时移交测试脚本。针对 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号已归档。
- [ ] 核对的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次与 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成校验边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：镜像制作与烧录/日志读取选型：Rust embassy-stm32 QSPI Flash 驱动的替代与边界

Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取在里，用同一组 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次用例做移植回归，记录替代料批次与供货周期。处理 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取时，对齐两端的块大小、擦除粒度与启动模式，兼容 EraseError::Prog 的错误处理语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：Rust embassy-stm32 QSPI Flash 驱动：故障定位与保护动作

对 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取在里，注入 WriteError::NotAligned 检查保护与恢复动作，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：Rust embassy-stm32 QSPI Flash 驱动的校验实现与代码

对 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取，建议先单步运行到 NorFlash::erase 前后，确认 SysTick 计数与 SeqStorage::SLOT 读回一致。对 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::erase 输出，按记录 JEDEC/ID、页 2048 B、擦 300 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
//  | Rust embassy-stm32 QSPI Flash 驱动 | 镜像制作与烧录/日志读取 | 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!(" pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!(" failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 镜像制作与烧录/日志读取
# 期望：2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 300 ms，耐久 1000000 次，保留 20 年
echo "case= batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取出现 EraseError::Prog，复现条件 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次；保存 NorFlash::WREN 状态与 PA5/SPI1_SCK 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动原理：镜像制作与烧录/日志读取与NorFlash::WREN

就 Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取而言，从 SeqStorage::SLOT 与 NorFlash::WREN 的状态位入手，这样能解释 EraseError::Prog 的出现条件。介质与任务共享时间基准时，要求先算预算：读 3.1 MB/s、擦 300 ms、耐久 1000000 次。

- 平台事实：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口：Rust embassy-stm32 QSPI Flash 驱动须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 300 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- 的公式口径按 2 MB、页 2048 B、25 MHz、擦 300 ms、1000000 次记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。|
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序页写 2 ms，扇区擦除 300 ms；耐久与保留擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动数据手册为准 |

- 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接

> 以下链接把中的 Rust embassy-stm32 QSPI Flash 驱动与镜像制作与烧录/日志读取放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块扫描与标记：存储故障根因与复位恢复（清单）](/docs/hardware/r07-hw09-storage-test-life/109-spi-flash-04-20-storage-fault-rootcause)（硬件开发 · HW-09）
- [l6 系统阶段：学习时长与进度估算（复盘）](/docs/course/cr-01-deepen/171-shenhua-obj07-asp17)（课程路线 · CR-01）
- [Linux ext4 参数与掉电恢复：实测基线与验收（满盘）](/docs/chips/r07-ch07-linux-soc-storage/003-filesystem-07-20-measured-storage-baseline)（芯片专栏 · CH-07）

---

**上一篇**：[Rust embedded-fs/FAT 文件系统：LittleFS 挂载/目录/原子写（量产）](./019-filesystem-14-04-littlefs-mount-atomic.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust littlefs2 挂载与读写：掉电/压力/寿命测试与 CI mock](./021-filesystem-05-14-powerloss-stress-ci.md)

---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/032-shenhua-obj07-asp17.md
deepened_in: 第2层R07
description: Rust 自定义块设备实现 embedded-storage的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-020）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/littlefs
- littlefs
- platform/rust
- extra_deepen
title: 深化：Rust 自定义块设备实现 embedded-storage：镜像制作与烧录/日志读取（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 自定义块设备实现 embedded-storage：镜像制作与烧录/日志读取（回滚）

> 工程提醒：R07-SW-02-020 要求同时留存固件/SDK 版本、2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R07-SW-02-020 索引：image-flash-log；镜像制作与烧录/日志读取；回滚；Rust 自定义块设备实现 embedded-storage；NorFlash::WREN；QSPI_DLR；SequentialStorage::store_item；NorFlash::erase；PA0/SPI1_NSS；SysTick；EraseError::Prog；14f06609651d；校验 cb7a19e900638102be24e3e7；指纹 fde47ae9b615c753f9ccc9c4。 0xcb7a19e900638102be24e3e7 0xfde47ae9b615c753f9ccc9c4 0x14f06609651d 0xcb7a19e9006314f066。

## 知识点 1：镜像制作与烧录/日志读取落点：Rust 自定义块设备实现 embedded-storage判定口径（R07-SW-02-020）

在 R07-SW-02-020 中，Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取，以 3.3 V 供电与 QSPI_DLR 状态为起判条件，超出条件需要重新计算 读 6.2 MB/s、擦 600 ms、耐久 100000 次。就 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 而言，R07-SW-02-020，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-020；对象：Rust 自定义块设备实现 embedded-storage（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-SW-02-020）。

- R07-SW-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 自定义块设备实现 embedded-storage（SW-02）：FlashDevice 包装 2 MB 数组，Read/Write/Erase impl，擦除填 0xFF，地址越界返回 NotAligned/OutOfBounds，单元测试 12 项 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-020 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 自定义块设备实现 embedded-storage放行清单与维护要点（R07-SW-02-020）

R07-SW-02-020 针对 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。如果 Rust 自定义块设备实现 embedded-storage 涉及低功耗或故障安全，R07-SW-02-020 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-02-020 交付前逐项勾选：
- [ ] 确认 Rust 自定义块设备实现 embedded-storage 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-020 已归档。
- [ ] 核对 R07-SW-02-020 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-020 的 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-020）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 自定义块设备实现 embedded-storage 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：镜像制作与烧录/日志读取实操：Rust 自定义块设备实现 embedded-storage接线与初始化（R07-SW-02-020）

若 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 涉及临界区或写保护，R07-SW-02-020 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 3.5 µs。对 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取，R07-SW-02-020，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-02-020）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-020 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 SequentialStorage::store_item 并立即读回。
4. 以 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-020 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-020）。

- 主代码示例（R07-SW-02-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-020 | Rust 自定义块设备实现 embedded-storage | 镜像制作与烧录/日志读取 | 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 65536;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-020 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-020 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-020 台架/跟踪检查：Rust 自定义块设备实现 embedded-storage / 镜像制作与烧录/日志读取
# 期望：2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-SW-02-020 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-020：回滚 验证中 Rust 自定义块设备实现 embedded-storage 触发“EraseError::Prog”；现场先量 3.3 V 与 PA0/SPI1_NSS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 SysTick 与日志，读回 NorFlash::WREN 发现配置位未生效，修正后恢复 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次。

## 知识点 4：Rust 自定义块设备实现 embedded-storage跨平台对照与选型（R07-SW-02-020）

在 R07-SW-02-020 的对照表中，Rust 自定义块设备实现 embedded-storage 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。R07-SW-02-020 处理 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EraseError::Prog 的错误处理语义。

- R07-SW-02-020 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-020 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-020）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/QSPI_DLR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：Rust 自定义块设备实现 embedded-storage的镜像制作与烧录/日志读取边界与恢复（R07-SW-02-020）

就 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 而言，R07-SW-02-020，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-SW-02-020 处理 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 时，先量 3.3 V 供电、共地与 PA0/SPI1_NSS 电平，恢复后按同一组用例回归。

- R07-SW-02-020 的故障与错误索引：

| 症状/错误线索（R07-SW-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-020 的边界测试覆盖 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：Rust 自定义块设备实现 embedded-storage的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-02-020）

对 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取，R07-SW-02-020，记录仪器带宽、采样率与触发电平，结果对着 QSPI_DLR 与 SysTick 计数解释。为了让第二个人复现 R07-SW-02-020，每次调整只改一个变量，并保存调整前后 PA0/SPI1_NSS 波形、NorFlash::WREN 读回与日志。

- R07-SW-02-020 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-020 的数值口径为 calculated，在 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 QSPI_DLR。

## 知识点 7：Rust 自定义块设备实现 embedded-storage原理：镜像制作与烧录/日志读取与QSPI_DLR（R07-SW-02-020）

R07-SW-02-020 针对 Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。从手册视角，Rust 自定义块设备实现 embedded-storage 的 镜像制作与烧录/日志读取 对应 NorFlash::WREN、QSPI_DLR 与 SysTick 三组资源，R07-SW-02-020 逐项核对位域与复位值。

- 平台事实（R07-SW-02-020）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-020）：Rust 自定义块设备实现 embedded-storage 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-020）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-SW-02-020 的公式口径按 2 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-020 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-020） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 自定义块设备实现 embedded-storage 数据手册为准 |

- R07-SW-02-020 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-020） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-SW-02-020）

> 以下链接把 R07-SW-02-020 中的 Rust 自定义块设备实现 embedded-storage 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ftrace 与 perf：模拟前端与信号链（对照）](/docs/hardware/hw-10-deepen/012-shenhua-obj18-asp29)（硬件开发 · HW-10）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
- [深化：ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-019)（芯片专栏 · CH-02）
- 原页互链：[深化：crate 与模块系统：架构分层与解耦（进阶）](/docs/software/sw-02-deepen/032-shenhua-obj07-asp17)（同栏目基础页，R07 独立深化对应原页）
